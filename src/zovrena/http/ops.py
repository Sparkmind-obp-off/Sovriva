"""Operations console API (workspace-scoped, membership + permission enforced).

Consequential actions (publication, price change on published products,
fulfillment requests, refunds, research -> product creation) are never executed
directly: they create ``action_approvals`` rows and take effect only when an
authorized human approves them. External effects (supplier messages, payment
gateway refunds, marketplace listing) stay manual and are labelled as such.
"""
from __future__ import annotations

import json
import re
import secrets

from ..agents.engine import WORKFLOWS, Deps, run_workflow
from ..commerce.orders import FULFILLABLE, REFUNDABLE, can_transition, restores_stock
from ..commerce.pricing import calculate_unit_economics, price_scenarios
from ..infra.db import ConstraintViolation
from ..providers.registry import ProviderRegistry
from ..security.authz import can_decide, has_permission
from .base import ApiError, HttpResponse, new_id, now_iso
from .support import (DEFAULT_SETTINGS, Validator, iso_hours_ago, iso_to_dt, load_settings, mask,
                      product_readiness, slugify, workspace_metrics)

ID = r"(?P<id>[A-Za-z0-9_-]{1,64})"
SUB = r"(?P<sub>[A-Za-z0-9_-]{1,64})"
WF = r"(?P<wf>[a-z_]{1,64})"
LIMIT = 200
IDEMPOTENCY_RE = re.compile(r"^[A-Za-z0-9_-]{8,64}$")
PRODUCT_LIST_COLS = ("id", "title", "slug", "status", "category_id", "currency", "price_minor", "compare_at_minor",
                     "image_url", "featured", "archived_at", "compliance_flags", "created_at", "updated_at")
SETTINGS_INT = {"margin_floor_bps": (0, 10000), "marketplace_fee_bps": (0, 10000), "payment_fee_bps": (0, 10000),
                "return_reserve_bps": (0, 10000), "flat_shipping_minor": (0, 10**10), "freshness_hours": (1, 720)}


def _loads(value, default):
    try:
        return json.loads(value) if value else default
    except (TypeError, ValueError):
        return default


def _dumps(value) -> str:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False, default=str)


def _clip(value, limit: int = 20000) -> str:
    text = _dumps(value)
    return text if len(text) <= limit else _dumps({"truncated": True, "size": len(text)})


def _insert(table: str, data: dict) -> tuple[str, list]:
    cols = list(data)
    return (f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({','.join('?' * len(cols))})", list(data.values()))


def _update(table: str, ws: str, rid: str, updates: dict, *, touch: bool = True, key: str = "id") -> tuple[str, list]:
    cols = list(updates)
    sets = ", ".join(f"{c} = ?" for c in cols) + (", updated_at = ?" if touch else "")
    params = [updates[c] for c in cols] + ([now_iso()] if touch else []) + [ws, rid]
    return (f"UPDATE {table} SET {sets} WHERE workspace_id = ? AND {key} = ?", params)


class OpsMixin:
    # ------------------------------------------------------------ routing
    def _ops_routes(self):
        return [
            ("GET", r"/dashboard", "dashboard.read", self.ops_dashboard),
            ("GET", r"/settings", "workspace.read", self.ops_settings_get),
            ("PATCH", r"/settings", "settings.write", self.ops_settings_patch),
            ("GET", r"/categories", "catalog.read", self.ops_categories),
            ("POST", r"/categories", "catalog.write", self.ops_category_create),
            ("PATCH", rf"/categories/{ID}", "catalog.write", self.ops_category_patch),
            ("GET", r"/products", "catalog.read", self.ops_products),
            ("POST", r"/products", "catalog.write", self.ops_product_create),
            ("GET", rf"/products/{ID}", "catalog.read", self.ops_product_get),
            ("PATCH", rf"/products/{ID}", "catalog.write", self.ops_product_patch),
            ("POST", rf"/products/{ID}/archive", "catalog.write", self.ops_product_archive),
            ("GET", rf"/products/{ID}/readiness", "catalog.read", self.ops_product_readiness),
            ("POST", rf"/products/{ID}/variants", "catalog.write", self.ops_variant_create),
            ("PATCH", rf"/products/{ID}/variants/{SUB}", "catalog.write", self.ops_variant_patch),
            ("POST", rf"/products/{ID}/publication-requests", "approvals.request", self.ops_publication_request),
            ("POST", rf"/products/{ID}/price-changes", "approvals.request", self.ops_price_change_request),
            ("GET", r"/suppliers", "suppliers.read", self.ops_suppliers),
            ("POST", r"/suppliers", "suppliers.write", self.ops_supplier_create),
            ("GET", rf"/suppliers/{ID}", "suppliers.read", self.ops_supplier_get),
            ("PATCH", rf"/suppliers/{ID}", "suppliers.write", self.ops_supplier_patch),
            ("POST", rf"/suppliers/{ID}/offers", "suppliers.write", self.ops_offer_create),
            ("PATCH", rf"/suppliers/{ID}/offers/{SUB}", "suppliers.write", self.ops_offer_patch),
            ("POST", r"/pricing/calculate", "pricing.calculate", self.ops_pricing),
            ("GET", r"/agents", "agents.read", self.ops_agents),
            ("POST", rf"/agents/{WF}/runs", "agents.run", self.ops_agent_run),
            ("GET", r"/agent-runs", "agents.read", self.ops_agent_runs),
            ("GET", rf"/agent-runs/{ID}", "agents.read", self.ops_agent_run_get),
            ("POST", rf"/agent-runs/{ID}/resume", "agents.run", self.ops_agent_run_resume),
            ("GET", r"/research", "research.read", self.ops_research),
            ("GET", rf"/research/{ID}", "research.read", self.ops_research_get),
            ("GET", r"/providers", "agents.read", self.ops_providers),
            ("GET", r"/approvals", "approvals.read", self.ops_approvals),
            ("GET", rf"/approvals/{ID}", "approvals.read", self.ops_approval_get),
            ("POST", rf"/approvals/{ID}/decision", "approvals.read", self.ops_approval_decide),
            ("GET", r"/orders", "orders.read", self.ops_orders),
            ("GET", rf"/orders/{ID}", "orders.read", self.ops_order_get),
            ("POST", rf"/orders/{ID}/transitions", "orders.manage", self.ops_order_transition),
            ("POST", rf"/orders/{ID}/payments", "payments.record", self.ops_order_payment),
            ("PATCH", rf"/orders/{ID}/fulfillment", "fulfillment.manage", self.ops_fulfillment_patch),
            ("POST", rf"/orders/{ID}/fulfillment-requests", "approvals.request", self.ops_fulfillment_request),
            ("POST", rf"/orders/{ID}/refund-requests", "approvals.request", self.ops_refund_request),
        ]

    async def ops_route(self, ctx, m, method, rest):
        for meth, pattern, permission, handler in self._ops_routes():
            if meth != method:
                continue
            match = re.fullmatch(pattern, rest)
            if match:
                await self.require(ctx, m, permission)
                return await handler(ctx, m, **match.groupdict())
        return None

    # ------------------------------------------------------------ helpers
    @staticmethod
    def _ok(data, status: int = 200, **extra) -> HttpResponse:
        return HttpResponse(status, {"data": data, **extra})

    async def _row(self, sql, params, what="Resource"):
        row = await self.db.first(sql, params)
        if not row:
            raise ApiError(404, "resource.not_found", f"{what} tidak ditemukan.")
        return row

    async def _product(self, ws, pid):
        return await self._row("SELECT * FROM products WHERE workspace_id = ? AND id = ?", (ws, pid), "Produk")

    async def _order(self, ws, oid):
        return await self._row("SELECT * FROM orders WHERE workspace_id = ? AND id = ?", (ws, oid), "Pesanan")

    def _actor(self, ctx) -> str:
        return f"user:{ctx.principal.user_id}"

    def _approval(self, ctx, ws, action_type, resource_type, resource_id, payload, risk) -> tuple[str, tuple[str, list]]:
        aid = new_id("apv")
        return aid, _insert("action_approvals", {
            "id": aid, "workspace_id": ws, "action_type": action_type, "resource_type": resource_type,
            "resource_id": resource_id, "payload_json": _clip(payload), "risk": risk,
            "requested_by": self._actor(ctx)})

    def _event(self, ws, oid, from_status, to_status, actor, note=""):
        return _insert("order_events", {"id": new_id("oev"), "workspace_id": ws, "order_id": oid,
                                        "from_status": from_status, "to_status": to_status, "actor_id": actor,
                                        "note": note[:500]})

    async def _pending_exists(self, ws, action_type, resource_id):
        return await self.db.first(
            "SELECT id FROM action_approvals WHERE workspace_id = ? AND action_type = ? AND resource_id = ? "
            "AND status = 'pending'", (ws, action_type, resource_id))

    # ------------------------------------------------------------ dashboard
    async def ops_dashboard(self, ctx, m):
        ws = m.workspace_id
        settings = await load_settings(self.db, ws)
        metrics = await workspace_metrics(self.db, ws, settings)
        approvals = await self.db.all(
            "SELECT id, action_type, resource_type, resource_id, risk, requested_by, created_at FROM action_approvals "
            "WHERE workspace_id = ? AND status = 'pending' ORDER BY created_at DESC LIMIT 5", (ws,))
        runs = await self.db.all(
            "SELECT id, workflow_id, status, duration_ms, started_at FROM agent_runs WHERE workspace_id = ? "
            "ORDER BY started_at DESC LIMIT 5", (ws,))
        events = []
        if has_permission(m.role, "audit.read"):
            events = await self.db.all(
                "SELECT action, resource_type, resource_id, actor_id, created_at FROM audit_events "
                "WHERE workspace_id = ? ORDER BY created_at DESC, id DESC LIMIT 10", (ws,))
        alerts = []
        if metrics["stale_offers"]:
            alerts.append({"level": "warning", "code": "stale_offers",
                           "message": f"{metrics['stale_offers']} penawaran supplier lebih tua dari {settings['freshness_hours']} jam."})
        if metrics["orders_pending_payment"]:
            alerts.append({"level": "info", "code": "orders_pending_payment",
                           "message": f"{metrics['orders_pending_payment']} pesanan menunggu konfirmasi pembayaran."})
        if metrics["pending_approvals"]:
            alerts.append({"level": "info", "code": "pending_approvals",
                           "message": f"{metrics['pending_approvals']} persetujuan menunggu keputusan."})
        if not settings["storefront_enabled"]:
            alerts.append({"level": "info", "code": "storefront_disabled", "message": "Toko online dinonaktifkan di pengaturan."})
        return self._ok({"metrics": metrics, "pending_approvals": approvals, "recent_runs": runs,
                         "recent_events": events, "alerts": alerts,
                         "modes": {"payment": "manual", "providers": "mock", "fulfillment": "manual"}})

    # ------------------------------------------------------------ settings
    async def ops_settings_get(self, ctx, m):
        return self._ok(await load_settings(self.db, m.workspace_id))

    async def ops_settings_patch(self, ctx, m):
        body = self.json_body(ctx)
        v = Validator(body, partial=True)
        updates = {}
        name = v.text("store_name", max_len=80)
        if name is not None:
            updates["store_name"] = name
        for key, (lo, hi) in SETTINGS_INT.items():
            val = v.integer(key, minimum=lo, maximum=hi)
            if val is not None:
                updates[key] = val
        for key in ("storefront_enabled", "agents_enabled"):
            val = v.boolean(key)
            if val is not None:
                updates[key] = int(val)
        if "free_shipping_threshold_minor" in body:
            if body["free_shipping_threshold_minor"] is None:
                updates["free_shipping_threshold_minor"] = None
            else:
                val = v.integer("free_shipping_threshold_minor", maximum=10**12)
                if val is not None:
                    updates["free_shipping_threshold_minor"] = val
        if v.errors:
            raise self.invalid(v.errors)
        if not updates:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        current = await load_settings(self.db, m.workspace_id)
        merged = {**current, **updates}
        if merged["marketplace_fee_bps"] + merged["payment_fee_bps"] + merged["return_reserve_bps"] >= 10000:
            raise self.invalid([{"field": "marketplace_fee_bps", "code": "combined_rates_must_be_below_100_percent"}])
        cols = [k for k in DEFAULT_SETTINGS if k != "payment_mode"]
        sql = (f"INSERT INTO workspace_settings (workspace_id, {', '.join(cols)}, updated_at) "
               f"VALUES (?, {','.join('?' * len(cols))}, ?) ON CONFLICT(workspace_id) DO UPDATE SET "
               + ", ".join(f"{c} = excluded.{c}" for c in cols) + ", updated_at = excluded.updated_at")
        await self.db.batch([
            (sql, [m.workspace_id] + [merged[c] for c in cols] + [now_iso()]),
            self.audit_statement(ctx, m.workspace_id, "settings.updated", "workspace_settings", m.workspace_id,
                                 {"changes": updates}),
        ])
        return self._ok(await load_settings(self.db, m.workspace_id))

    # ------------------------------------------------------------ categories
    async def ops_categories(self, ctx, m):
        rows = await self.db.all(
            "SELECT c.id, c.name, c.slug, c.parent_id, c.status, c.created_at, (SELECT COUNT(*) FROM products p "
            "WHERE p.workspace_id = c.workspace_id AND p.category_id = c.id) AS product_count FROM categories c "
            "WHERE c.workspace_id = ? ORDER BY c.name LIMIT ?", (m.workspace_id, LIMIT))
        return self._ok(rows)

    async def ops_category_create(self, ctx, m):
        v = Validator(self.json_body(ctx))
        name = v.text("name", required=True, max_len=100)
        slug = v.slug("slug")
        parent = v.text("parent_id", max_len=64)
        if v.errors:
            raise self.invalid(v.errors)
        if parent:
            await self._row("SELECT id FROM categories WHERE workspace_id = ? AND id = ?", (m.workspace_id, parent),
                            "Kategori induk")
        cid = new_id("cat")
        data = {"id": cid, "workspace_id": m.workspace_id, "name": name, "slug": slug or slugify(name), "parent_id": parent}
        try:
            await self.db.batch([_insert("categories", data),
                                 self.audit_statement(ctx, m.workspace_id, "category.created", "category", cid, {"name": name})])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "Slug kategori sudah digunakan.")
        return self._ok({"id": cid, "slug": data["slug"]}, 201)

    async def ops_category_patch(self, ctx, m, id):
        await self._row("SELECT id FROM categories WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Kategori")
        body = self.json_body(ctx)
        v = Validator(body, partial=True)
        updates = {}
        for key, val in (("name", v.text("name", max_len=100)), ("slug", v.slug("slug")),
                         ("status", v.choice("status", ("active", "inactive")))):
            if val is not None:
                updates[key] = val
        if "parent_id" in body:
            parent = body["parent_id"]
            if parent is not None and (not isinstance(parent, str) or parent == id):
                v.errors.append({"field": "parent_id", "code": "invalid_parent"})
            elif parent:
                await self._row("SELECT id FROM categories WHERE workspace_id = ? AND id = ?", (m.workspace_id, parent),
                                "Kategori induk")
            updates["parent_id"] = parent
        if v.errors:
            raise self.invalid(v.errors)
        if not updates:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        try:
            await self.db.batch([_update("categories", m.workspace_id, id, updates, touch=False),
                                 self.audit_statement(ctx, m.workspace_id, "category.updated", "category", id, updates)])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "Slug kategori sudah digunakan.")
        return self._ok({"id": id, **updates})

    # ------------------------------------------------------------ products
    def _product_input(self, body, partial):
        v = Validator(body, partial=partial)
        out = {}

        def put(key, value):
            if value is not None:
                out[key] = value

        put("title", v.text("title", required=True, max_len=240))
        put("slug", v.slug("slug"))
        put("short_description", v.text("short_description", max_len=300, min_len=0))
        put("description", v.text("description", max_len=5000, min_len=0, multiline=True))
        put("price_minor", v.integer("price_minor", minimum=100))
        put("compare_at_minor", v.integer("compare_at_minor", minimum=100))
        put("image_url", v.url("image_url"))
        gallery = v.url_list("gallery")
        if gallery is not None:
            out["gallery_json"] = _dumps(gallery)
        attributes = v.string_map("attributes")
        if attributes is not None:
            out["attributes_json"] = _dumps(attributes)
        put("weight_grams", v.integer("weight_grams", minimum=1, maximum=100000))
        put("shipping_info", v.text("shipping_info", max_len=500, min_len=0, multiline=True))
        featured = v.boolean("featured")
        if featured is not None:
            out["featured"] = int(featured)
        put("compliance_flags", v.integer("compliance_flags", maximum=50))
        if "category_id" in body:
            if body["category_id"] in (None, ""):
                out["category_id"] = None
            else:
                put("category_id", v.text("category_id", max_len=64))
        return v, out

    async def _check_category(self, ws, data):
        if data.get("category_id"):
            await self._row("SELECT id FROM categories WHERE workspace_id = ? AND id = ?", (ws, data["category_id"]),
                            "Kategori")

    async def ops_products(self, ctx, m):
        q = ctx.request.query
        where, params = ["p.workspace_id = ?"], [m.workspace_id]
        if q.get("status"):
            where.append("p.status = ?")
            params.append(q["status"][:20])
        if q.get("category_id"):
            where.append("p.category_id = ?")
            params.append(q["category_id"][:64])
        if q.get("q"):
            where.append("p.title LIKE ?")
            params.append(f"%{q['q'][:80]}%")
        if q.get("archived") != "1":
            where.append("p.archived_at IS NULL")
        cols = ", ".join(f"p.{c}" for c in PRODUCT_LIST_COLS)
        rows = await self.db.all(
            f"SELECT {cols}, c.name AS category_name, (SELECT COALESCE(SUM(v.stock_quantity), 0) FROM product_variants v "
            "WHERE v.workspace_id = p.workspace_id AND v.product_id = p.id AND v.status = 'active') AS stock "
            "FROM products p LEFT JOIN categories c ON c.workspace_id = p.workspace_id AND c.id = p.category_id "
            f"WHERE {' AND '.join(where)} ORDER BY p.created_at DESC, p.id LIMIT ?", params + [LIMIT])
        return self._ok(rows)

    async def ops_product_create(self, ctx, m):
        body = self.json_body(ctx)
        v, data = self._product_input(body, False)
        sku = v.text("sku", max_len=64)
        stock = v.integer("stock_quantity", maximum=10**7)
        if v.errors:
            raise self.invalid(v.errors)
        await self._check_category(m.workspace_id, data)
        data.setdefault("slug", f"{slugify(data['title'])[:110]}-{secrets.token_hex(2)}")
        pid, vid = new_id("prd"), new_id("var")
        row = {"id": pid, "workspace_id": m.workspace_id, "created_by": ctx.principal.user_id, "status": "candidate", **data}
        try:
            await self.db.batch([
                _insert("products", row),
                _insert("product_variants", {"id": vid, "workspace_id": m.workspace_id, "product_id": pid,
                                             "sku": sku or f"ZOV-{secrets.token_hex(3).upper()}", "name": "Default",
                                             "stock_quantity": stock or 0}),
                self.audit_statement(ctx, m.workspace_id, "product.created", "product", pid, {"title": data["title"]}),
            ])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "Slug produk atau SKU sudah digunakan.")
        return self._ok({"id": pid, "slug": data["slug"], "status": "candidate", "variant_id": vid}, 201)

    async def ops_product_get(self, ctx, m, id):
        ws = m.workspace_id
        p = await self._product(ws, id)
        p["gallery"] = _loads(p.pop("gallery_json", None), [])
        p["attributes"] = _loads(p.pop("attributes_json", None), {})
        p["evidence"] = _loads(p.pop("evidence_json", None), [])
        variants = await self.db.all(
            "SELECT id, sku, name, options_json, price_minor, stock_quantity, status, created_at FROM product_variants "
            "WHERE workspace_id = ? AND product_id = ? ORDER BY created_at", (ws, id))
        for var in variants:
            var["options"] = _loads(var.pop("options_json", None), {})
        settings = await load_settings(self.db, ws)
        offers = await self.db.all(
            "SELECT o.id, o.supplier_id, s.name AS supplier_name, s.status AS supplier_status, o.supplier_sku, "
            "o.supplier_cost_minor, o.shipping_cost_minor, o.stock_quantity, o.lead_time_days, o.source_url, o.status, "
            "o.checked_at, o.created_at FROM supplier_offers o JOIN suppliers s ON s.workspace_id = o.workspace_id "
            "AND s.id = o.supplier_id WHERE o.workspace_id = ? AND o.product_id = ? ORDER BY o.created_at DESC", (ws, id))
        cutoff = iso_hours_ago(int(settings["freshness_hours"]))
        for offer in offers:
            offer["stale"] = (offer["checked_at"] or offer["created_at"]) < cutoff
        readiness = await product_readiness(self.db, ws, {**p, "gallery_json": None}, settings)
        approvals = await self.db.all(
            "SELECT id, action_type, status, risk, requested_by, decided_by, decision_note, created_at, decided_at "
            "FROM action_approvals WHERE workspace_id = ? AND resource_type = 'product' AND resource_id = ? "
            "ORDER BY created_at DESC LIMIT 20", (ws, id))
        return self._ok({"product": p, "variants": variants, "offers": offers, "readiness": readiness,
                         "approvals": approvals})

    async def ops_product_patch(self, ctx, m, id):
        p = await self._product(m.workspace_id, id)
        body = self.json_body(ctx)
        v, data = self._product_input(body, True)
        status = v.choice("status", ("candidate", "researching", "review", "approved", "paused", "rejected"))
        if v.errors:
            raise self.invalid(v.errors)
        if status == "approved" and not has_permission(m.role, "approvals.decide"):
            await self.audit_denied(ctx, m, "catalog.approve")
            raise ApiError(403, "authz.forbidden", "Hanya owner/admin yang dapat menyetujui produk.")
        if p["status"] == "published":
            if status is not None and status != "paused":
                raise ApiError(409, "product.invalid_transition", "Produk terbit hanya dapat dijeda (paused).")
            if "price_minor" in data and data["price_minor"] != p["price_minor"]:
                raise ApiError(409, "price.approval_required",
                               "Produk sudah terbit: ajukan perubahan harga melalui persetujuan.")
        if status is not None:
            data["status"] = status
            if status == "approved":
                data["approved_by"] = ctx.principal.user_id
                data["approved_at"] = now_iso()
        if not data:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        await self._check_category(m.workspace_id, data)
        try:
            await self.db.batch([
                _update("products", m.workspace_id, id, data),
                self.audit_statement(ctx, m.workspace_id, "product.updated", "product", id,
                                     {"fields": sorted(data), "before_status": p["status"], "after_status": data.get("status", p["status"])}),
            ])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "Slug produk sudah digunakan.")
        return self._ok({"id": id, "status": data.get("status", p["status"])})

    async def ops_product_archive(self, ctx, m, id):
        p = await self._product(m.workspace_id, id)
        if p["archived_at"]:
            raise ApiError(409, "product.already_archived", "Produk sudah diarsipkan.")
        updates = {"archived_at": now_iso(), "featured": 0}
        if p["status"] == "published":
            updates["status"] = "paused"
        await self.db.batch([_update("products", m.workspace_id, id, updates),
                             self.audit_statement(ctx, m.workspace_id, "product.archived", "product", id, {})])
        return self._ok({"id": id, "archived": True})

    async def ops_product_readiness(self, ctx, m, id):
        p = await self._product(m.workspace_id, id)
        return self._ok(await product_readiness(self.db, m.workspace_id, p, await load_settings(self.db, m.workspace_id)))

    async def ops_variant_create(self, ctx, m, id):
        await self._product(m.workspace_id, id)
        v = Validator(self.json_body(ctx))
        sku = v.text("sku", required=True, max_len=64)
        name = v.text("name", max_len=120) or "Default"
        options = v.string_map("options", max_items=10) or {}
        price = v.integer("price_minor", minimum=100)
        stock = v.integer("stock_quantity", required=True, maximum=10**7)
        if v.errors:
            raise self.invalid(v.errors)
        vid = new_id("var")
        try:
            await self.db.batch([
                _insert("product_variants", {"id": vid, "workspace_id": m.workspace_id, "product_id": id, "sku": sku,
                                             "name": name, "options_json": _dumps(options), "price_minor": price,
                                             "stock_quantity": stock}),
                self.audit_statement(ctx, m.workspace_id, "variant.created", "product_variant", vid, {"product_id": id, "sku": sku}),
            ])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "SKU sudah digunakan.")
        return self._ok({"id": vid}, 201)

    async def ops_variant_patch(self, ctx, m, id, sub):
        p = await self._product(m.workspace_id, id)
        var = await self._row("SELECT * FROM product_variants WHERE workspace_id = ? AND product_id = ? AND id = ?",
                              (m.workspace_id, id, sub), "Varian")
        body = self.json_body(ctx)
        v = Validator(body, partial=True)
        updates = {}
        for key, val in (("name", v.text("name", max_len=120)), ("stock_quantity", v.integer("stock_quantity", maximum=10**7)),
                         ("status", v.choice("status", ("active", "inactive")))):
            if val is not None:
                updates[key] = val
        if "price_minor" in body:
            price = None if body["price_minor"] is None else v.integer("price_minor", minimum=100)
            if p["status"] == "published" and price != var["price_minor"]:
                raise ApiError(409, "price.approval_required", "Produk sudah terbit: ubah harga melalui persetujuan.")
            updates["price_minor"] = price
        if v.errors:
            raise self.invalid(v.errors)
        if not updates:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        await self.db.batch([
            _update("product_variants", m.workspace_id, sub, updates, touch=False),
            self.audit_statement(ctx, m.workspace_id, "variant.updated", "product_variant", sub,
                                 {"before": {k: var[k] for k in updates}, "after": updates}),
        ])
        return self._ok({"id": sub, **updates})

    async def ops_publication_request(self, ctx, m, id):
        ws = m.workspace_id
        p = await self._product(ws, id)
        if p["status"] == "published":
            raise ApiError(409, "product.already_published", "Produk sudah terbit.")
        if await self._pending_exists(ws, "product_publication", id):
            raise ApiError(409, "approval.already_pending", "Permintaan publikasi sudah menunggu keputusan.")
        readiness = await product_readiness(self.db, ws, p, await load_settings(self.db, ws))
        if not readiness["ready_for_approval"]:
            raise ApiError(422, "product.not_ready", "Produk belum siap diajukan untuk publikasi.",
                           {"blockers": readiness["blockers"]})
        aid, stmt = self._approval(ctx, ws, "product_publication", "product", id,
                                   {"title": p["title"], "price_minor": p["price_minor"], "margin": readiness["margin"],
                                    "offer": readiness["offer"]}, "high")
        await self.db.batch([stmt, self.audit_statement(ctx, ws, "approval.requested", "product", id,
                                                        {"approval_id": aid, "action_type": "product_publication"})])
        return self._ok({"approval_id": aid, "status": "pending"}, 201)

    async def ops_price_change_request(self, ctx, m, id):
        ws = m.workspace_id
        p = await self._product(ws, id)
        v = Validator(self.json_body(ctx))
        new_price = v.integer("new_price_minor", required=True, minimum=100)
        reason = v.text("reason", required=True, min_len=3, max_len=300)
        if v.errors:
            raise self.invalid(v.errors)
        if new_price == p["price_minor"]:
            raise self.invalid([{"field": "new_price_minor", "code": "unchanged"}])
        if await self._pending_exists(ws, "price_change", id):
            raise ApiError(409, "approval.already_pending", "Perubahan harga lain masih menunggu keputusan.")
        settings = await load_settings(self.db, ws)
        offer = (await product_readiness(self.db, ws, p, settings))["offer"]

        def margin(price):
            if not offer or not price:
                return None
            return calculate_unit_economics(selling_price_minor=price, supplier_cost_minor=offer["supplier_cost_minor"],
                                            shipping_cost_minor=offer["shipping_cost_minor"],
                                            marketplace_fee_bps=settings["marketplace_fee_bps"],
                                            payment_fee_bps=settings["payment_fee_bps"],
                                            return_reserve_bps=settings["return_reserve_bps"])["contribution_margin_bps"]
        payload = {"title": p["title"], "old_price_minor": p["price_minor"], "new_price_minor": new_price, "reason": reason,
                   "margin_old_bps": margin(p["price_minor"]), "margin_new_bps": margin(new_price),
                   "margin_floor_bps": settings["margin_floor_bps"]}
        aid, stmt = self._approval(ctx, ws, "price_change", "product", id, payload, "high")
        await self.db.batch([stmt, self.audit_statement(ctx, ws, "approval.requested", "product", id,
                                                        {"approval_id": aid, "action_type": "price_change"})])
        return self._ok({"approval_id": aid, "status": "pending", **payload}, 201)

    # ------------------------------------------------------------ suppliers
    def _supplier_input(self, body, partial):
        v = Validator(body, partial=partial)
        out = {}
        for key, val in (("name", v.text("name", required=True, max_len=160)),
                         ("contact_name", v.text("contact_name", max_len=120)),
                         ("contact_phone", v.text("contact_phone", max_len=40)),
                         ("website_url", v.url("website_url")),
                         ("fulfillment_model", v.choice("fulfillment_model", ("supplier_direct", "dropship", "wholesale", "marketplace"))),
                         ("min_order_qty", v.integer("min_order_qty", minimum=1, maximum=100000)),
                         ("notes", v.text("notes", max_len=2000, min_len=0, multiline=True))):
            if val is not None:
                out[key] = val
        country = v.text("country_code", min_len=2, max_len=2)
        if country is not None:
            if not country.isalpha():
                v.errors.append({"field": "country_code", "code": "iso_alpha2"})
            out["country_code"] = country.upper()
        email = v.text("contact_email", max_len=200)
        if email is not None:
            if "@" not in email or " " in email:
                v.errors.append({"field": "contact_email", "code": "invalid_email"})
            out["contact_email"] = email
        return v, out

    async def ops_suppliers(self, ctx, m):
        rows = await self.db.all(
            "SELECT s.id, s.name, s.status, s.fulfillment_model, s.country_code, s.reliability_score, s.min_order_qty, "
            "s.created_at, (SELECT COUNT(*) FROM supplier_offers o WHERE o.workspace_id = s.workspace_id "
            "AND o.supplier_id = s.id) AS offer_count FROM suppliers s WHERE s.workspace_id = ? "
            "ORDER BY s.created_at DESC LIMIT ?", (m.workspace_id, LIMIT))
        return self._ok(rows)

    async def ops_supplier_create(self, ctx, m):
        v, data = self._supplier_input(self.json_body(ctx), False)
        if v.errors:
            raise self.invalid(v.errors)
        sid = new_id("sup")
        await self.db.batch([
            _insert("suppliers", {"id": sid, "workspace_id": m.workspace_id, "status": "draft", **data}),
            self.audit_statement(ctx, m.workspace_id, "supplier.created", "supplier", sid, {"name": data["name"]}),
        ])
        return self._ok({"id": sid, "status": "draft"}, 201)

    async def ops_supplier_get(self, ctx, m, id):
        s = await self._row("SELECT * FROM suppliers WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Supplier")
        s["evaluation"] = _loads(s.pop("evaluation_json", None), {})
        if not has_permission(m.role, "suppliers.write"):
            s["contact_email"], s["contact_phone"] = mask(s.get("contact_email")), mask(s.get("contact_phone"))
        settings = await load_settings(self.db, m.workspace_id)
        offers = await self.db.all(
            "SELECT o.id, o.product_id, p.title AS product_title, o.supplier_sku, o.supplier_cost_minor, o.shipping_cost_minor, "
            "o.stock_quantity, o.lead_time_days, o.source_url, o.status, o.checked_at, o.created_at FROM supplier_offers o "
            "JOIN products p ON p.workspace_id = o.workspace_id AND p.id = o.product_id "
            "WHERE o.workspace_id = ? AND o.supplier_id = ? ORDER BY o.created_at DESC", (m.workspace_id, id))
        cutoff = iso_hours_ago(int(settings["freshness_hours"]))
        for offer in offers:
            offer["stale"] = (offer["checked_at"] or offer["created_at"]) < cutoff
        return self._ok({"supplier": s, "offers": offers})

    async def ops_supplier_patch(self, ctx, m, id):
        s = await self._row("SELECT * FROM suppliers WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Supplier")
        body = self.json_body(ctx)
        v, data = self._supplier_input(body, True)
        status = v.choice("status", ("draft", "under_review", "approved", "paused", "rejected"))
        if v.errors:
            raise self.invalid(v.errors)
        if status in ("approved", "rejected") and not has_permission(m.role, "approvals.decide"):
            await self.audit_denied(ctx, m, "suppliers.decide")
            raise ApiError(403, "authz.forbidden", "Hanya owner/admin yang dapat menyetujui atau menolak supplier.")
        if status is not None:
            data["status"] = status
            if status == "approved":
                data["terms_reviewed_at"] = now_iso()
        if not data:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        await self.db.batch([
            _update("suppliers", m.workspace_id, id, data),
            self.audit_statement(ctx, m.workspace_id, "supplier.updated", "supplier", id,
                                 {"fields": sorted(data), "before_status": s["status"], "after_status": data.get("status", s["status"])}),
        ])
        return self._ok({"id": id, "status": data.get("status", s["status"])})

    async def ops_offer_create(self, ctx, m, id):
        await self._row("SELECT id FROM suppliers WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Supplier")
        v = Validator(self.json_body(ctx))
        product_id = v.text("product_id", required=True, max_len=64)
        data = {}
        for key, val in (("supplier_sku", v.text("supplier_sku", max_len=64)),
                         ("supplier_cost_minor", v.integer("supplier_cost_minor", required=True)),
                         ("shipping_cost_minor", v.integer("shipping_cost_minor")),
                         ("stock_quantity", v.integer("stock_quantity", maximum=10**7)),
                         ("lead_time_days", v.integer("lead_time_days", maximum=365)),
                         ("source_url", v.url("source_url"))):
            if val is not None:
                data[key] = val
        if v.errors:
            raise self.invalid(v.errors)
        await self._product(m.workspace_id, product_id)
        oid = new_id("off")
        await self.db.batch([
            _insert("supplier_offers", {"id": oid, "workspace_id": m.workspace_id, "product_id": product_id,
                                        "supplier_id": id, "status": "draft", "checked_at": now_iso(), **data}),
            self.audit_statement(ctx, m.workspace_id, "offer.created", "supplier_offer", oid,
                                 {"supplier_id": id, "product_id": product_id, "supplier_cost_minor": data["supplier_cost_minor"]}),
        ])
        return self._ok({"id": oid}, 201)

    async def ops_offer_patch(self, ctx, m, id, sub):
        offer = await self._row("SELECT * FROM supplier_offers WHERE workspace_id = ? AND supplier_id = ? AND id = ?",
                                (m.workspace_id, id, sub), "Penawaran")
        body = self.json_body(ctx)
        v = Validator(body, partial=True)
        data = {}
        for key, val in (("supplier_cost_minor", v.integer("supplier_cost_minor")),
                         ("shipping_cost_minor", v.integer("shipping_cost_minor")),
                         ("stock_quantity", v.integer("stock_quantity", maximum=10**7)),
                         ("lead_time_days", v.integer("lead_time_days", maximum=365)),
                         ("source_url", v.url("source_url")),
                         ("status", v.choice("status", ("draft", "review", "approved", "paused", "rejected")))):
            if val is not None:
                data[key] = val
        refresh = v.boolean("refresh")
        if v.errors:
            raise self.invalid(v.errors)
        if refresh or any(k in data for k in ("supplier_cost_minor", "shipping_cost_minor", "stock_quantity", "lead_time_days")):
            data["checked_at"] = now_iso()
        if not data:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        await self.db.batch([
            _update("supplier_offers", m.workspace_id, sub, data),
            self.audit_statement(ctx, m.workspace_id, "offer.updated", "supplier_offer", sub,
                                 {"before": {k: offer.get(k) for k in data}, "after": data}),
        ])
        return self._ok({"id": sub, **data})

    # ------------------------------------------------------------ pricing
    async def ops_pricing(self, ctx, m):
        body = self.json_body(ctx)
        settings = await load_settings(self.db, m.workspace_id)
        args = {k: body[k] for k in ("selling_price_minor", "supplier_cost_minor", "shipping_cost_minor",
                                     "packaging_cost_minor", "other_cost_minor", "discount_minor", "fixed_costs_minor")
                if k in body and body[k] is not None}
        for key in ("marketplace_fee_bps", "payment_fee_bps", "return_reserve_bps"):
            args[key] = body.get(key, settings[key]) if body.get(key) is not None else settings[key]
        if "selling_price_minor" not in args or "supplier_cost_minor" not in args:
            raise self.invalid([{"field": "selling_price_minor", "code": "required"},
                                {"field": "supplier_cost_minor", "code": "required"}])
        try:
            result = calculate_unit_economics(**args)
            scenarios = []
            if isinstance(body.get("scenario_prices"), list):
                base = {k: val for k, val in args.items() if k != "selling_price_minor"}
                scenarios = price_scenarios(base, body["scenario_prices"])
        except (ValueError, TypeError) as exc:
            raise self.invalid([{"field": "*", "code": str(exc)}])
        result["margin_floor_bps"] = settings["margin_floor_bps"]
        result["meets_floor"] = (result["contribution_margin_bps"] or 0) >= settings["margin_floor_bps"]
        return self._ok({"result": result, "scenarios": scenarios, "method": "deterministic decimal (ROUND_HALF_UP)"})

    # ------------------------------------------------------------ agents
    def _agent_tools(self, ws, settings):
        db = self.db

        async def web_search(keyword):
            live = [s for s in ProviderRegistry().status() if s.capability.value == "web_search" and s.enabled]
            if live:  # never true in MVP: registry is default-deny
                raise PermissionError("live_providers_not_implemented")
            return {"provider_id": "mock_search", "mode": "mock", "hypotheses": [
                f"Permintaan untuk '{keyword}' belum diverifikasi: periksa jumlah terjual dan ulasan di marketplace secara manual.",
                f"Bandingkan minimal 5 listing pesaing untuk '{keyword}' (harga, rating, keluhan utama).",
                "Penyedia riset eksternal nonaktif (kebijakan Rp0); butir ini dibuat dari template, bukan data pasar."]}

        async def supplier_read(sid):
            return await db.first("SELECT id, name, status, reliability_score FROM suppliers WHERE workspace_id = ? AND id = ?",
                                  (ws, sid))

        async def catalog_read(pid):
            p = await db.first("SELECT * FROM products WHERE workspace_id = ? AND id = ?", (ws, pid))
            if p:
                p["attributes"] = _loads(p.get("attributes_json"), {})
            return p

        async def readiness_read(pid):
            p = await db.first("SELECT * FROM products WHERE workspace_id = ? AND id = ?", (ws, pid))
            if not p:
                return None
            r = await product_readiness(db, ws, p, settings)
            return {k: r[k] for k in ("eligible", "ready_for_approval", "blockers")}

        async def orders_read():
            rows = await db.all(
                "SELECT o.id, o.status, o.created_at, f.status AS fulfillment_status, f.tracking_number FROM orders o "
                "LEFT JOIN fulfillments f ON f.workspace_id = o.workspace_id AND f.order_id = o.id "
                "WHERE o.workspace_id = ? ORDER BY o.created_at DESC LIMIT 500", (ws,))
            for row in rows:
                dt = iso_to_dt(row["created_at"])
                row["created_ts"] = dt.timestamp() if dt else 0
            return rows

        async def order_read(oid):
            return await db.first(
                "SELECT o.id, o.order_number, o.status, f.courier, f.tracking_number FROM orders o LEFT JOIN fulfillments f "
                "ON f.workspace_id = o.workspace_id AND f.order_id = o.id WHERE o.workspace_id = ? AND o.id = ?", (ws, oid))

        async def metrics_read():
            return await workspace_metrics(db, ws, settings)

        return {"web_search": web_search, "supplier_read": supplier_read, "catalog_read": catalog_read,
                "readiness_read": readiness_read, "orders_read": orders_read, "order_read": order_read,
                "metrics_read": metrics_read}

    async def ops_agents(self, ctx, m):
        stats = {r["workflow_id"]: r for r in await self.db.all(
            "SELECT workflow_id, COUNT(*) AS runs, MAX(started_at) AS last_run FROM agent_runs WHERE workspace_id = ? "
            "GROUP BY workflow_id", (m.workspace_id,))}
        settings = await load_settings(self.db, m.workspace_id)
        data = [{**wf.describe(), "runs": stats.get(wid, {}).get("runs", 0), "last_run": stats.get(wid, {}).get("last_run")}
                for wid, wf in WORKFLOWS.items()]
        return self._ok(data, agents_enabled=bool(settings["agents_enabled"]))

    def _run_effects(self, ctx, ws, wf, run_id, payload, result) -> tuple[list, dict]:
        """Consequential records for a finished run (never for failed/paused runs)."""
        stmts, extra = [], {}
        if result["status"] not in ("completed", "awaiting_approval"):
            return stmts, extra
        out = result["output"]
        if wf == "product_research":
            clean = result["state"].get("clean", {})
            rid = new_id("rsr")
            stmts.append(_insert("research_records", {
                "id": rid, "workspace_id": ws, "title": clean.get("title", "Riset"), "status": "awaiting_approval",
                "input_json": _clip(payload), "verified_evidence_json": _clip(out.get("verified_evidence", [])),
                "hypotheses_json": _clip(out.get("hypotheses", [])), "score_json": _clip(out.get("score", {})),
                "margin_json": _clip(out.get("margin", {})), "recommendation": out["recommendation"]["decision"],
                "run_id": run_id, "created_by": ctx.principal.user_id}))
            aid, stmt = self._approval(ctx, ws, "research_recommendation", "research", rid, {
                "title": clean.get("title"), "decision": out["recommendation"]["decision"],
                "blockers": out["recommendation"]["blockers"], "score": out["score"]["total"],
                "supplier_id": clean.get("supplier_id"), "target_price_minor": clean.get("target_price_minor"),
                "supplier_cost_minor": clean.get("supplier_cost_minor"),
                "shipping_cost_minor": clean.get("shipping_cost_minor")}, "medium")
            stmts.append(stmt)
            extra = {"research_id": rid, "approval_id": aid}
        if wf == "supplier_evaluation":
            evaluation = out["evaluation"]
            stmts.append(("UPDATE suppliers SET evaluation_json = ?, reliability_score = ?, status = CASE WHEN status = 'draft' "
                          "THEN 'under_review' ELSE status END, updated_at = ? WHERE workspace_id = ? AND id = ?",
                          (_clip(evaluation), evaluation["score"], now_iso(), ws, payload.get("supplier_id"))))
        return stmts, extra

    @staticmethod
    def _checkpoint_rows(run_id, ws, result) -> list:
        return [_insert("agent_checkpoints", {
            "id": new_id("ckp"), "run_id": run_id, "workspace_id": ws, "step": cp["step"], "node": cp["node"],
            "state_json": _clip({"status": cp["status"], **cp["state"]}, 8000)}) for cp in result["checkpoints"]]

    @staticmethod
    def _flush_checkpoint(saver, thread_id, result) -> list:
        """Native checkpoint statements; an oversized checkpoint downgrades to non-resumable."""
        from ..agents.checkpoint import CheckpointError

        try:
            return saver.flush_statements(thread_id) if result["resumable"] else saver.clear_statements(thread_id)
        except CheckpointError as exc:
            print(f"checkpoint_not_persisted {thread_id} {type(exc).__name__}")
            result["resumable"], result["next"] = False, []
            return saver.clear_statements(thread_id)

    def _run_response(self, run_id, wf, result, extra, status=201, **more):
        return self._ok({"run_id": run_id, "thread_id": run_id, "workflow_id": wf, "engine": "langgraph",
                         "status": result["status"], "output": result["output"], "error": result["error"],
                         "tools": result["tools"], "resumable": result["resumable"], "next": result["next"],
                         "checkpoints": [{k: c[k] for k in ("step", "node", "status")} for c in result["checkpoints"]],
                         "duration_ms": result["duration_ms"], **extra, **more}, status)

    async def _replay_run(self, ws, key):
        row = await self.db.first(
            "SELECT id, workflow_id, status, error, resumable, next_nodes_json, output_json FROM agent_runs "
            "WHERE workspace_id = ? AND idempotency_key = ?", (ws, key))
        if not row:
            return None
        return self._ok({"run_id": row["id"], "thread_id": row["id"], "workflow_id": row["workflow_id"],
                         "engine": "langgraph", "status": row["status"], "error": row["error"],
                         "output": _loads(row["output_json"], {}), "resumable": bool(row["resumable"]),
                         "next": _loads(row["next_nodes_json"], []), "replayed": True})

    async def ops_agent_run(self, ctx, m, wf):
        from ..agents.checkpoint import D1CheckpointSaver

        ws = m.workspace_id
        if wf not in WORKFLOWS:
            raise ApiError(404, "resource.not_found", "Workflow tidak ditemukan.")
        settings = await load_settings(self.db, ws)
        if not settings["agents_enabled"]:
            raise ApiError(409, "agents.disabled", "Agen dinonaktifkan di pengaturan workspace.")
        key = ctx.request.headers.get("idempotency-key")
        if key is not None and not IDEMPOTENCY_RE.match(key):
            raise self.invalid([{"field": "Idempotency-Key", "code": "invalid_format"}])
        body = self.json_body(ctx)
        payload = body.get("input", {})
        if not isinstance(payload, dict):
            raise self.invalid([{"field": "input", "code": "object_required"}])
        if key and (replay := await self._replay_run(ws, key)):
            return replay
        deps = Deps(allowed_tools=frozenset(WORKFLOWS[wf].tools), tools=self._agent_tools(ws, settings), settings=settings)
        run_id = new_id("run")
        saver = D1CheckpointSaver(self.db, ws)
        result = await run_workflow(wf, payload, deps, saver=saver, thread_id=run_id)
        checkpoint_stmts = self._flush_checkpoint(saver, run_id, result)
        stmts = [_insert("agent_runs", {
            "id": run_id, "workspace_id": ws, "workflow_id": wf, "status": result["status"], "engine": "langgraph",
            "input_json": _clip(payload), "output_json": _clip(result["output"]), "tools_json": _dumps(result["tools"]),
            "error": result["error"], "started_by": self._actor(ctx), "correlation_id": ctx.correlation_id,
            "duration_ms": result["duration_ms"], "ended_at": now_iso(), "thread_id": run_id, "idempotency_key": key,
            "resumable": int(result["resumable"]), "next_nodes_json": _dumps(result["next"])})]
        stmts += self._checkpoint_rows(run_id, ws, result) + checkpoint_stmts
        effects, extra = self._run_effects(ctx, ws, wf, run_id, payload, result)
        stmts += effects
        stmts.append(self.audit_statement(ctx, ws, "agent.run", "agent_run", run_id,
                                          {"workflow": wf, "status": result["status"], "error": result["error"],
                                           "resumable": result["resumable"]}))
        try:
            await self.db.batch(stmts)
        except ConstraintViolation:
            if key and (replay := await self._replay_run(ws, key)):  # concurrent duplicate lost the race
                return replay
            raise
        return self._run_response(run_id, wf, result, extra)

    async def ops_agent_run_resume(self, ctx, m, id):
        from ..agents.checkpoint import CheckpointError, D1CheckpointSaver

        ws = m.workspace_id
        run = await self._row("SELECT * FROM agent_runs WHERE workspace_id = ? AND id = ?", (ws, id), "Run")
        settings = await load_settings(self.db, ws)
        if not settings["agents_enabled"]:
            raise ApiError(409, "agents.disabled", "Agen dinonaktifkan di pengaturan workspace.")
        wf = run["workflow_id"]
        if wf not in WORKFLOWS or not run.get("resumable") or not run.get("thread_id"):
            raise ApiError(409, "agents.not_resumable", "Run ini tidak dapat dilanjutkan.")
        last = await self.db.first("SELECT MAX(step) AS step FROM agent_checkpoints WHERE workspace_id = ? AND run_id = ?",
                                   (ws, id))
        deps = Deps(allowed_tools=frozenset(WORKFLOWS[wf].tools), tools=self._agent_tools(ws, settings), settings=settings)
        saver = D1CheckpointSaver(self.db, ws)
        try:
            result = await run_workflow(wf, None, deps, saver=saver, thread_id=run["thread_id"], resume=True,
                                        step_offset=int((last or {}).get("step") or 0))
        except CheckpointError:
            raise ApiError(409, "agents.not_resumable", "Run ini tidak dapat dilanjutkan.")
        payload = _loads(run["input_json"], {})
        checkpoint_stmts = self._flush_checkpoint(saver, run["thread_id"], result)
        resume_count = int(run.get("resume_count") or 0) + 1
        stmts = [("UPDATE agent_runs SET status = ?, output_json = ?, tools_json = ?, error = ?, resumable = ?, "
                  "next_nodes_json = ?, resume_count = ?, duration_ms = COALESCE(duration_ms, 0) + ?, ended_at = ? "
                  "WHERE workspace_id = ? AND id = ? AND resume_count = ?",
                  (result["status"], _clip(result["output"]),
                   _dumps(_loads(run.get("tools_json"), []) + result["tools"]), result["error"],
                   int(result["resumable"]), _dumps(result["next"]), resume_count, result["duration_ms"], now_iso(),
                   ws, id, resume_count - 1))]
        stmts += self._checkpoint_rows(id, ws, result) + checkpoint_stmts
        effects, extra = self._run_effects(ctx, ws, wf, id, payload, result)
        stmts += effects
        stmts.append(self.audit_statement(ctx, ws, "agent.resume", "agent_run", id,
                                          {"workflow": wf, "status": result["status"], "error": result["error"],
                                           "resume_count": resume_count}))
        try:
            await self.db.batch(stmts)
        except ConstraintViolation:  # a concurrent resume replaced the checkpoint first
            raise ApiError(409, "agents.resume_conflict", "Run sedang/sudah dilanjutkan oleh permintaan lain.")
        return self._run_response(id, wf, result, extra, 200, resume_count=resume_count)

    async def ops_agent_runs(self, ctx, m):
        q = ctx.request.query
        where, params = ["workspace_id = ?"], [m.workspace_id]
        if q.get("workflow_id"):
            where.append("workflow_id = ?")
            params.append(q["workflow_id"][:64])
        rows = await self.db.all(
            f"SELECT id, workflow_id, status, engine, error, started_by, duration_ms, started_at, ended_at FROM agent_runs "
            f"WHERE {' AND '.join(where)} ORDER BY started_at DESC LIMIT ?", params + [LIMIT])
        return self._ok(rows)

    async def ops_agent_run_get(self, ctx, m, id):
        run = await self._row("SELECT * FROM agent_runs WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Run")
        for key, default in (("input_json", {}), ("output_json", {}), ("tools_json", []), ("next_nodes_json", [])):
            run[key[:-5]] = _loads(run.pop(key, None), default)
        run["resumable"] = bool(run.get("resumable"))
        checkpoints = await self.db.all(
            "SELECT step, node, state_json, created_at FROM agent_checkpoints WHERE run_id = ? AND workspace_id = ? ORDER BY step",
            (id, m.workspace_id))
        for cp in checkpoints:
            cp["state"] = _loads(cp.pop("state_json"), {})
        return self._ok({"run": run, "checkpoints": checkpoints})

    async def ops_research(self, ctx, m):
        rows = await self.db.all(
            "SELECT id, title, status, recommendation, score_json, run_id, product_id, created_by, created_at FROM research_records "
            "WHERE workspace_id = ? ORDER BY created_at DESC LIMIT ?", (m.workspace_id, LIMIT))
        for row in rows:
            row["score"] = _loads(row.pop("score_json"), {}).get("total")
        return self._ok(rows)

    async def ops_research_get(self, ctx, m, id):
        r = await self._row("SELECT * FROM research_records WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Riset")
        for key, default in (("input_json", {}), ("verified_evidence_json", []), ("hypotheses_json", []),
                             ("score_json", {}), ("margin_json", {})):
            r[key[:-5]] = _loads(r.pop(key), default)
        return self._ok(r)

    async def ops_providers(self, ctx, m):
        items = [{"provider_id": s.provider_id, "capability": s.capability.value, "enabled": s.enabled,
                  "mode": s.mode.value, "health": "disabled", "reason": s.reason,
                  "cost_policy": "Berbayar/belum diverifikasi - aktivasi memerlukan persetujuan owner"}
                 for s in ProviderRegistry().status()]
        items += [
            {"provider_id": "mock_search", "capability": "web_search", "enabled": True, "mode": "mock", "health": "healthy",
             "reason": "default_mock", "cost_policy": "Rp0"},
            {"provider_id": "template_llm", "capability": "text_generation", "enabled": True, "mode": "mock",
             "health": "healthy", "reason": "LangChain PromptTemplate, tanpa panggilan model", "cost_policy": "Rp0"},
            {"provider_id": "workers_ai", "capability": "text_generation", "enabled": False, "mode": "mock",
             "health": "disabled", "reason": "not_activated", "cost_policy": "Alokasi gratis belum diverifikasi"},
            {"provider_id": "manual_payment", "capability": "payments", "enabled": True, "mode": "manual", "health": "healthy",
             "reason": "Belum ada payment gateway; pembayaran dikonfirmasi manual oleh owner/admin", "cost_policy": "Rp0"},
            {"provider_id": "manual_shipping", "capability": "shipping", "enabled": True, "mode": "manual", "health": "healthy",
             "reason": "Resi diisi manual; belum ada integrasi kurir", "cost_policy": "Rp0"},
            {"provider_id": "manual_marketplace", "capability": "marketplace", "enabled": True, "mode": "manual",
             "health": "healthy", "reason": "Listing marketplace dikelola manual", "cost_policy": "Rp0"},
        ]
        return self._ok(items)

    # ------------------------------------------------------------ approvals
    async def ops_approvals(self, ctx, m):
        status = ctx.request.query.get("status")
        where, params = ["workspace_id = ?"], [m.workspace_id]
        if status:
            where.append("status = ?")
            params.append(status[:20])
        rows = await self.db.all(
            "SELECT id, action_type, resource_type, resource_id, risk, status, requested_by, decided_by, decision_note, "
            f"payload_json, created_at, decided_at FROM action_approvals WHERE {' AND '.join(where)} "
            "ORDER BY created_at DESC LIMIT ?", params + [LIMIT])
        for row in rows:
            row["payload"] = _loads(row.pop("payload_json"), {})
            row["can_decide"] = row["status"] == "pending" and can_decide(m.role, row["action_type"])
        return self._ok(rows)

    async def ops_approval_get(self, ctx, m, id):
        a = await self._row("SELECT * FROM action_approvals WHERE workspace_id = ? AND id = ?", (m.workspace_id, id), "Persetujuan")
        a["payload"] = _loads(a.pop("payload_json"), {})
        a["result"] = _loads(a.pop("result_json"), {})
        a["can_decide"] = a["status"] == "pending" and can_decide(m.role, a["action_type"])
        return self._ok(a)

    async def ops_approval_decide(self, ctx, m, id):
        ws = m.workspace_id
        a = await self._row("SELECT * FROM action_approvals WHERE workspace_id = ? AND id = ?", (ws, id), "Persetujuan")
        if a["status"] != "pending":
            raise ApiError(409, "approval.already_decided", "Persetujuan ini sudah diputuskan.")
        if not can_decide(m.role, a["action_type"]):
            await self.audit_denied(ctx, m, f"approvals.decide.{a['action_type']}")
            raise ApiError(403, "authz.forbidden", "Peran Anda tidak dapat memutuskan jenis persetujuan ini.")
        v = Validator(self.json_body(ctx))
        decision = v.choice("decision", ("approved", "rejected"), required=True)
        note = v.text("note", required=True, min_len=3, max_len=1000, multiline=True)
        if v.errors:
            raise self.invalid(v.errors)
        if a["requested_by"] == self._actor(ctx):
            roles = ("owner",) if a["action_type"] in ("price_change", "refund", "product_publication") else ("owner", "admin")
            others = await self.db.first(
                f"SELECT COUNT(*) AS n FROM workspace_members WHERE workspace_id = ? AND status = 'active' "
                f"AND clerk_user_id != ? AND role IN ({','.join('?' * len(roles))})",
                (ws, ctx.principal.user_id, *roles))
            if others["n"] > 0:
                raise ApiError(403, "approval.self_decision", "Permintaan Anda sendiri harus diputuskan oleh approver lain.")
        payload = _loads(a["payload_json"], {})
        status, result, effects = decision, {}, []
        if decision == "approved":
            status, result, effects = await self._apply_approval(ctx, ws, a, payload)
        else:
            if a["action_type"] == "research_recommendation":
                effects.append(("UPDATE research_records SET status = 'rejected' WHERE workspace_id = ? AND id = ?",
                                (ws, a["resource_id"])))
            if a["action_type"] == "fulfillment_request":
                effects.append(_update("fulfillments", ws, a["resource_id"], {"status": "assigned"}, key="order_id"))
        stmts = [("UPDATE action_approvals SET status = ?, decided_by = ?, decision_note = ?, decided_at = ?, result_json = ? "
                  "WHERE workspace_id = ? AND id = ? AND status = 'pending'",
                  (status, self._actor(ctx), note, now_iso(), _clip(result), ws, id))] + effects
        stmts.append(self.audit_statement(ctx, ws, "approval.decided", a["resource_type"], a["resource_id"],
                                          {"approval_id": id, "action_type": a["action_type"], "decision": decision,
                                           "status": status, "result": result}))
        await self.db.batch(stmts)
        return self._ok({"id": id, "status": status, "result": result})

    async def _apply_approval(self, ctx, ws, a, payload):
        kind, rid, actor = a["action_type"], a["resource_id"], self._actor(ctx)
        if kind == "product_publication":
            p = await self._product(ws, rid)
            readiness = await product_readiness(self.db, ws, p, await load_settings(self.db, ws), owner_approval=True)
            if not readiness["eligible"]:
                return "failed", {"blockers": readiness["blockers"]}, []
            return "approved", {"published": True}, [_update("products", ws, rid, {
                "status": "published", "approved_by": ctx.principal.user_id, "approved_at": now_iso()})]
        if kind == "price_change":
            await self._product(ws, rid)
            return "approved", {"price_minor": payload["new_price_minor"]}, [
                _update("products", ws, rid, {"price_minor": payload["new_price_minor"]})]
        if kind == "fulfillment_request":
            order = await self._order(ws, rid)
            if order["status"] not in FULFILLABLE:
                return "failed", {"reason": f"order_status_{order['status']}"}, []
            note = "Disetujui. Integrasi supplier nonaktif: kirim permintaan ke supplier secara manual, lalu isi resi."
            stmts = [_update("fulfillments", ws, rid, {"status": "requested", "notes": note}, key="order_id")]
            if order["status"] == "paid":
                stmts += [_update("orders", ws, rid, {"status": "processing"}),
                          self._event(ws, rid, "paid", "processing", actor, "Permintaan fulfillment disetujui")]
            return "approved", {"note": note}, stmts
        if kind == "refund":
            order = await self._order(ws, rid)
            if order["status"] not in REFUNDABLE:
                return "failed", {"reason": f"order_status_{order['status']}"}, []
            note = "Refund dicatat. Pengembalian dana dieksekusi manual di kanal pembayaran (gateway belum aktif)."
            return "approved", {"note": note}, [
                _update("orders", ws, rid, {"status": "refunded", "payment_status": "refunded"}),
                self._event(ws, rid, order["status"], "refunded", actor, payload.get("reason", "")[:300])]
        if kind == "research_recommendation":
            research = await self._row("SELECT * FROM research_records WHERE workspace_id = ? AND id = ?", (ws, rid), "Riset")
            if research["product_id"]:
                return "failed", {"reason": "product_already_created"}, []
            pid, vid = new_id("prd"), new_id("var")
            requester = (a["requested_by"] or "").replace("user:", "") or ctx.principal.user_id
            product = {"id": pid, "workspace_id": ws, "title": research["title"][:240],
                       "slug": f"{slugify(research['title'])[:110]}-{secrets.token_hex(2)}", "status": "review",
                       "created_by": requester, "evidence_json": research["verified_evidence_json"] or "[]"}
            if payload.get("target_price_minor"):
                product["price_minor"] = payload["target_price_minor"]
            stmts = [_insert("products", product),
                     _insert("product_variants", {"id": vid, "workspace_id": ws, "product_id": pid,
                                                  "sku": f"ZOV-{secrets.token_hex(3).upper()}", "name": "Default",
                                                  "stock_quantity": 0})]
            sid = payload.get("supplier_id")
            if sid and payload.get("supplier_cost_minor") is not None and await self.db.first(
                    "SELECT id FROM suppliers WHERE workspace_id = ? AND id = ?", (ws, sid)):
                stmts.append(_insert("supplier_offers", {
                    "id": new_id("off"), "workspace_id": ws, "product_id": pid, "supplier_id": sid, "status": "draft",
                    "supplier_cost_minor": payload["supplier_cost_minor"],
                    "shipping_cost_minor": payload.get("shipping_cost_minor") or 0, "checked_at": now_iso()}))
            stmts.append(("UPDATE research_records SET status = 'approved', product_id = ? WHERE workspace_id = ? AND id = ?",
                          (pid, ws, rid)))
            return "approved", {"product_id": pid}, stmts
        return "failed", {"reason": "unsupported_action"}, []

    # ------------------------------------------------------------ orders
    async def ops_orders(self, ctx, m):
        status = ctx.request.query.get("status")
        where, params = ["o.workspace_id = ?"], [m.workspace_id]
        if status:
            where.append("o.status = ?")
            params.append(status[:20])
        rows = await self.db.all(
            "SELECT o.id, o.order_number, o.status, o.payment_status, o.total_minor, o.created_at, "
            "f.status AS fulfillment_status FROM orders o LEFT JOIN fulfillments f ON f.workspace_id = o.workspace_id "
            f"AND f.order_id = o.id WHERE {' AND '.join(where)} ORDER BY o.created_at DESC LIMIT ?", params + [LIMIT])
        return self._ok(rows)

    async def ops_order_get(self, ctx, m, id):
        ws = m.workspace_id
        o = await self._order(ws, id)
        o["contact"] = _loads(o.pop("contact_json"), {})
        o["shipping_address"] = _loads(o.pop("shipping_address_json"), {})
        if not has_permission(m.role, "orders.manage"):
            o["contact"] = {k: mask(val) for k, val in o["contact"].items()}
            o["shipping_address"] = {k: mask(val) for k, val in o["shipping_address"].items()}
            o["customer_clerk_user_id"] = mask(o["customer_clerk_user_id"])
        items = await self.db.all("SELECT product_id, variant_id, title, variant_name, quantity, unit_price_minor, "
                                  "line_total_minor FROM order_items WHERE workspace_id = ? AND order_id = ?", (ws, id))
        events = await self.db.all("SELECT from_status, to_status, actor_id, note, created_at FROM order_events "
                                   "WHERE workspace_id = ? AND order_id = ? ORDER BY created_at, id", (ws, id))
        fulfillment = await self.db.first(
            "SELECT f.*, s.name AS supplier_name, s.status AS supplier_status FROM fulfillments f LEFT JOIN suppliers s "
            "ON s.workspace_id = f.workspace_id AND s.id = f.supplier_id WHERE f.workspace_id = ? AND f.order_id = ?", (ws, id))
        approvals = await self.db.all(
            "SELECT id, action_type, status, risk, created_at, decided_at FROM action_approvals WHERE workspace_id = ? "
            "AND resource_type = 'order' AND resource_id = ? ORDER BY created_at DESC", (ws, id))
        return self._ok({"order": o, "items": items, "events": events, "fulfillment": fulfillment, "approvals": approvals})

    async def ops_order_transition(self, ctx, m, id):
        ws = m.workspace_id
        o = await self._order(ws, id)
        v = Validator(self.json_body(ctx))
        target = v.choice("to", ("cancelled", "processing", "shipped", "delivered", "completed"), required=True)
        note = v.text("note", max_len=500, min_len=0, multiline=True) or ""
        if v.errors:
            raise self.invalid(v.errors)
        if not can_transition(o["status"], target):
            raise ApiError(409, "order.invalid_transition", f"Status {o['status']} tidak dapat diubah ke {target}.")
        fulfillment = await self.db.first("SELECT * FROM fulfillments WHERE workspace_id = ? AND order_id = ?", (ws, id))
        if target == "shipped" and not (fulfillment and fulfillment["tracking_number"]):
            raise ApiError(422, "fulfillment.tracking_required", "Isi kurir dan nomor resi sebelum menandai terkirim.")
        stmts = [_update("orders", ws, id, {"status": target}), self._event(ws, id, o["status"], target, self._actor(ctx), note)]
        if restores_stock(o["status"], target):
            for item in await self.db.all("SELECT variant_id, quantity FROM order_items WHERE workspace_id = ? AND order_id = ?", (ws, id)):
                stmts.append(("UPDATE product_variants SET stock_quantity = stock_quantity + ? WHERE workspace_id = ? AND id = ?",
                              (item["quantity"], ws, item["variant_id"])))
        mapping = {"shipped": "shipped", "delivered": "delivered", "cancelled": "cancelled"}
        if target in mapping and fulfillment:
            stmts.append(_update("fulfillments", ws, id, {"status": mapping[target]}, key="order_id"))
        stmts.append(self.audit_statement(ctx, ws, "order.transitioned", "order", id, {"from": o["status"], "to": target}))
        await self.db.batch(stmts)
        return self._ok({"id": id, "status": target})

    async def ops_order_payment(self, ctx, m, id):
        ws = m.workspace_id
        o = await self._order(ws, id)
        if o["status"] != "pending_payment":
            raise ApiError(409, "order.invalid_transition", "Hanya pesanan yang menunggu pembayaran yang dapat dikonfirmasi.")
        v = Validator(self.json_body(ctx))
        note = v.text("note", required=True, min_len=3, max_len=300)
        if v.errors:
            raise self.invalid(v.errors)
        await self.db.batch([
            _update("orders", ws, id, {"status": "paid", "payment_status": "received"}),
            self._event(ws, id, "pending_payment", "paid", self._actor(ctx), f"Pembayaran manual dikonfirmasi: {note}"),
            self.audit_statement(ctx, ws, "payment.recorded", "order", id, {"mode": "manual", "amount_minor": o["total_minor"]}),
        ])
        return self._ok({"id": id, "status": "paid", "payment_status": "received"})

    async def ops_fulfillment_patch(self, ctx, m, id):
        ws = m.workspace_id
        o = await self._order(ws, id)
        f = await self._row("SELECT * FROM fulfillments WHERE workspace_id = ? AND order_id = ?", (ws, id), "Fulfillment")
        body = self.json_body(ctx)
        v = Validator(body, partial=True)
        data = {}
        for key, val in (("courier", v.text("courier", max_len=60)), ("tracking_number", v.text("tracking_number", max_len=80)),
                         ("notes", v.text("notes", max_len=1000, min_len=0, multiline=True)),
                         ("status", v.choice("status", ("assigned", "shipped", "delivered", "exception")))):
            if val is not None:
                data[key] = val
        supplier_id = v.text("supplier_id", max_len=64)
        if v.errors:
            raise self.invalid(v.errors)
        if supplier_id:
            supplier = await self._row("SELECT id, status FROM suppliers WHERE workspace_id = ? AND id = ?", (ws, supplier_id), "Supplier")
            if supplier["status"] != "approved":
                raise ApiError(422, "supplier.not_approved", "Hanya supplier berstatus approved yang dapat ditugaskan.")
            data["supplier_id"] = supplier_id
            if f["status"] in ("unassigned", "exception") and "status" not in data:
                data["status"] = "assigned"
        if not data:
            raise self.invalid([{"field": "*", "code": "no_changes"}])
        stmts = []
        new_status = data.get("status")
        if new_status == "assigned" and not (data.get("supplier_id") or f["supplier_id"]):
            raise ApiError(422, "fulfillment.supplier_required", "Tetapkan supplier terlebih dahulu.")
        if new_status == "shipped":
            if not (data.get("tracking_number") or f["tracking_number"]):
                raise ApiError(422, "fulfillment.tracking_required", "Nomor resi wajib diisi.")
            if o["status"] != "processing":
                raise ApiError(409, "order.invalid_transition", "Pesanan harus berstatus processing (permintaan fulfillment disetujui).")
            stmts += [_update("orders", ws, id, {"status": "shipped"}),
                      self._event(ws, id, "processing", "shipped", self._actor(ctx), f"Dikirim: {data.get('courier') or f['courier'] or ''} {data.get('tracking_number') or f['tracking_number']}")]
        if new_status == "delivered":
            if o["status"] != "shipped":
                raise ApiError(409, "order.invalid_transition", "Pesanan belum berstatus shipped.")
            stmts += [_update("orders", ws, id, {"status": "delivered"}),
                      self._event(ws, id, "shipped", "delivered", self._actor(ctx), "Diterima pelanggan")]
        stmts.insert(0, _update("fulfillments", ws, id, data, key="order_id"))
        stmts.append(self.audit_statement(ctx, ws, "fulfillment.updated", "order", id, data))
        await self.db.batch(stmts)
        return self._ok({"order_id": id, **data})

    async def ops_fulfillment_request(self, ctx, m, id):
        ws = m.workspace_id
        o = await self._order(ws, id)
        if o["status"] not in FULFILLABLE:
            raise ApiError(409, "order.not_fulfillable", "Pesanan harus sudah dibayar.")
        f = await self._row("SELECT * FROM fulfillments WHERE workspace_id = ? AND order_id = ?", (ws, id), "Fulfillment")
        if not f["supplier_id"] or f["status"] not in ("assigned", "exception"):
            raise ApiError(422, "fulfillment.supplier_required", "Tetapkan supplier yang disetujui terlebih dahulu.")
        if await self._pending_exists(ws, "fulfillment_request", id):
            raise ApiError(409, "approval.already_pending", "Permintaan fulfillment sudah menunggu keputusan.")
        items = await self.db.all("SELECT title, variant_name, quantity FROM order_items WHERE workspace_id = ? AND order_id = ?", (ws, id))
        supplier = await self.db.first("SELECT name FROM suppliers WHERE workspace_id = ? AND id = ?", (ws, f["supplier_id"]))
        aid, stmt = self._approval(ctx, ws, "fulfillment_request", "order", id, {
            "order_number": o["order_number"], "supplier_id": f["supplier_id"], "supplier_name": supplier["name"] if supplier else None,
            "items": items, "mode": "manual (integrasi supplier nonaktif)"}, "medium")
        await self.db.batch([stmt, _update("fulfillments", ws, id, {"status": "awaiting_approval"}, key="order_id"),
                             self.audit_statement(ctx, ws, "approval.requested", "order", id,
                                                  {"approval_id": aid, "action_type": "fulfillment_request"})])
        return self._ok({"approval_id": aid, "status": "pending"}, 201)

    async def ops_refund_request(self, ctx, m, id):
        ws = m.workspace_id
        o = await self._order(ws, id)
        if o["status"] not in REFUNDABLE:
            raise ApiError(409, "order.not_refundable", "Status pesanan tidak dapat direfund.")
        v = Validator(self.json_body(ctx))
        reason = v.text("reason", required=True, min_len=3, max_len=300)
        if v.errors:
            raise self.invalid(v.errors)
        if await self._pending_exists(ws, "refund", id):
            raise ApiError(409, "approval.already_pending", "Permintaan refund sudah menunggu keputusan.")
        aid, stmt = self._approval(ctx, ws, "refund", "order", id, {"order_number": o["order_number"],
                                                                   "amount_minor": o["total_minor"], "reason": reason}, "high")
        await self.db.batch([stmt, self.audit_statement(ctx, ws, "approval.requested", "order", id,
                                                        {"approval_id": aid, "action_type": "refund"})])
        return self._ok({"approval_id": aid, "status": "pending"}, 201)
