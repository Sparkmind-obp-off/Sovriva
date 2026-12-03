"""Customer storefront API.

- Catalog reads are public and expose only ``published`` products of the
  storefront workspace (``STOREFRONT_WORKSPACE_ID``) when the owner enabled the
  storefront in settings. Costs, suppliers and margins are never exposed.
- Customer endpoints require a verified Clerk session and are scoped strictly
  to the caller's own Clerk user id (customers are not workspace members).
- Checkout re-validates price and stock server-side, decrements stock
  atomically (conditional UPDATE) and is idempotent per customer + key.
- Payment mode is ``manual``: no gateway is called and no money is collected
  by the system; the order waits for owner/admin confirmation.
"""
from __future__ import annotations

import json
import re
import secrets
import time

from ..commerce.pricing import compute_cart
from ..infra.db import ConstraintViolation
from .base import ApiError, HttpResponse, new_id
from .support import Validator, load_settings

PUBLIC_PRODUCT_COLS = ("id", "title", "slug", "short_description", "price_minor", "compare_at_minor", "image_url",
                       "featured", "category_id", "created_at")
IDEMPOTENCY_RE = re.compile(r"^[A-Za-z0-9_-]{8,64}$")
SORTS = {"newest": "p.created_at DESC", "price_asc": "p.price_minor ASC", "price_desc": "p.price_minor DESC",
         "featured": "p.featured DESC, p.created_at DESC"}


def _loads(value, default):
    try:
        return json.loads(value) if value else default
    except (TypeError, ValueError):
        return default


class StoreMixin:
    async def store_route(self, ctx, method, path):
        q = ctx.request.query
        if method == "GET" and path == "/api/v1/store/info":
            return await self.store_info()
        if method == "GET" and path == "/api/v1/store/categories":
            return await self.store_categories()
        if method == "GET" and path == "/api/v1/store/products":
            return await self.store_products(q)
        match = re.fullmatch(r"/api/v1/store/products/(?P<slug>[a-z0-9-]{1,120})", path)
        if method == "GET" and match:
            return await self.store_product(match.group("slug"))
        if method == "POST" and path == "/api/v1/store/cart/quote":
            return await self.store_quote(ctx)
        if path.startswith("/api/v1/store/me") or path == "/api/v1/store/checkout":
            principal = await self.authenticate(ctx)
            if method == "POST" and path == "/api/v1/store/checkout":
                return await self.store_checkout(ctx, principal)
            if method == "GET" and path == "/api/v1/store/me":
                return await self.store_profile(principal)
            if method == "PUT" and path == "/api/v1/store/me":
                return await self.store_profile_save(ctx, principal)
            if method == "GET" and path == "/api/v1/store/me/orders":
                return await self.store_orders(principal)
            match = re.fullmatch(r"/api/v1/store/me/orders/(?P<id>[A-Za-z0-9_-]{1,64})", path)
            if method == "GET" and match:
                return await self.store_order(principal, match.group("id"))
            match = re.fullmatch(r"/api/v1/store/me/orders/(?P<id>[A-Za-z0-9_-]{1,64})/cancel", path)
            if method == "POST" and match:
                return await self.store_order_cancel(ctx, principal, match.group("id"))
        return None

    # ---------------------------------------------------------------- helpers
    def store_workspace(self) -> str | None:
        ws = str(self.env.get("STOREFRONT_WORKSPACE_ID") or "").strip()
        return ws or None

    async def _store(self):
        ws = self.store_workspace()
        if not ws:
            raise ApiError(503, "store.not_configured", "Toko belum dikonfigurasi.")
        settings = await load_settings(self.db, ws)
        if not settings["storefront_enabled"]:
            raise ApiError(503, "store.disabled", "Toko sedang tidak aktif.")
        return ws, settings

    async def store_info(self):
        ws = self.store_workspace()
        if not ws:
            return HttpResponse(200, {"data": {"enabled": False, "reason": "not_configured"}})
        settings = await load_settings(self.db, ws)
        return HttpResponse(200, {"data": {
            "enabled": bool(settings["storefront_enabled"]), "store_name": settings["store_name"], "currency": "IDR",
            "flat_shipping_minor": settings["flat_shipping_minor"],
            "free_shipping_threshold_minor": settings["free_shipping_threshold_minor"],
            "payment_mode": "manual",
            "payment_instructions": settings.get("payment_instructions") or "",
            "payment_note": "Pembayaran online belum aktif. Pesanan dikonfirmasi manual oleh tim ZOVRENA."}})

    async def store_categories(self):
        ws, _ = await self._store()
        rows = await self.db.all(
            "SELECT c.id, c.name, c.slug, (SELECT COUNT(*) FROM products p WHERE p.workspace_id = c.workspace_id "
            "AND p.category_id = c.id AND p.status = 'published' AND p.archived_at IS NULL) AS product_count "
            "FROM categories c WHERE c.workspace_id = ? AND c.status = 'active' ORDER BY c.name", (ws,))
        return HttpResponse(200, {"data": [r for r in rows if r["product_count"]]})

    def _public_where(self):
        return ("p.workspace_id = ? AND p.status = 'published' AND p.archived_at IS NULL AND p.price_minor IS NOT NULL "
                "AND (p.category_id IS NULL OR EXISTS (SELECT 1 FROM categories c WHERE c.workspace_id = p.workspace_id "
                "AND c.id = p.category_id AND c.status = 'active'))")

    async def store_products(self, q):
        ws, _ = await self._store()
        where, params = [self._public_where()], [ws]
        if q.get("q"):
            where.append("(p.title LIKE ? OR p.short_description LIKE ?)")
            term = f"%{q['q'][:80]}%"
            params += [term, term]
        if q.get("category"):
            where.append("p.category_id = (SELECT id FROM categories WHERE workspace_id = p.workspace_id AND slug = ?)")
            params.append(q["category"][:120])
        for key, op in (("min_price", ">="), ("max_price", "<=")):
            if q.get(key, "").isdigit():
                where.append(f"p.price_minor {op} ?")
                params.append(int(q[key]))
        if q.get("featured") == "1":
            where.append("p.featured = 1")
        order = SORTS.get(q.get("sort", "featured"), SORTS["featured"])
        cols = ", ".join(f"p.{c}" for c in PUBLIC_PRODUCT_COLS)
        rows = await self.db.all(
            f"SELECT {cols}, (SELECT COALESCE(SUM(v.stock_quantity), 0) FROM product_variants v WHERE v.workspace_id = p.workspace_id "
            "AND v.product_id = p.id AND v.status = 'active') AS stock FROM products p "
            f"WHERE {' AND '.join(where)} ORDER BY {order}, p.id LIMIT 60", params)
        for row in rows:
            row["in_stock"] = row.pop("stock") > 0
        return HttpResponse(200, {"data": rows})

    async def store_product(self, slug):
        ws, settings = await self._store()
        p = await self.db.first(
            "SELECT p.*, c.name AS category_name, c.slug AS category_slug FROM products p LEFT JOIN categories c "
            f"ON c.workspace_id = p.workspace_id AND c.id = p.category_id WHERE {self._public_where()} AND p.slug = ?", (ws, slug))
        if not p:
            raise ApiError(404, "resource.not_found", "Produk tidak ditemukan.")
        variants = await self.db.all(
            "SELECT id, name, options_json, price_minor, stock_quantity FROM product_variants WHERE workspace_id = ? "
            "AND product_id = ? AND status = 'active' ORDER BY created_at", (ws, p["id"]))
        public_variants = [{"id": v["id"], "name": v["name"], "options": _loads(v["options_json"], {}),
                            "price_minor": v["price_minor"] or p["price_minor"], "in_stock": v["stock_quantity"] > 0,
                            "low_stock": 0 < v["stock_quantity"] <= 5} for v in variants]
        related = await self.db.all(
            f"SELECT p.slug, p.title, p.price_minor, p.image_url FROM products p WHERE {self._public_where()} AND p.id != ? "
            "AND (p.category_id IS ? OR p.category_id = ?) ORDER BY p.featured DESC, p.created_at DESC LIMIT 4",
            (ws, p["id"], p["category_id"], p["category_id"]))
        product = {k: p[k] for k in ("id", "title", "slug", "short_description", "description", "price_minor",
                                     "compare_at_minor", "image_url", "weight_grams", "shipping_info", "category_name",
                                     "category_slug")}
        product["gallery"] = _loads(p["gallery_json"], [])
        product["attributes"] = _loads(p["attributes_json"], {})
        return HttpResponse(200, {"data": {"product": product, "variants": public_variants, "related": related,
                                           "shipping": {"flat_shipping_minor": settings["flat_shipping_minor"],
                                                        "free_shipping_threshold_minor": settings["free_shipping_threshold_minor"]}}})

    async def _price_lines(self, ws, settings, items):
        if not isinstance(items, list) or not 1 <= len(items) <= 30:
            raise self.invalid([{"field": "items", "code": "list_1_30"}])
        merged = {}
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("variant_id"), str):
                raise self.invalid([{"field": "items", "code": "variant_id_required"}])
            qty = item.get("quantity")
            if isinstance(qty, bool) or not isinstance(qty, int) or not 1 <= qty <= 99:
                raise self.invalid([{"field": "items", "code": "quantity_1_99"}])
            merged[item["variant_id"]] = merged.get(item["variant_id"], 0) + qty
        lines, problems = [], []
        for vid, qty in merged.items():
            row = await self.db.first(
                "SELECT v.id AS variant_id, v.name AS variant_name, v.stock_quantity, COALESCE(v.price_minor, p.price_minor) AS price, "
                "p.id AS product_id, p.title, p.slug, p.image_url FROM product_variants v JOIN products p ON p.workspace_id = v.workspace_id "
                f"AND p.id = v.product_id WHERE {self._public_where()} AND v.workspace_id = ? AND v.id = ? AND v.status = 'active'",
                (ws, ws, vid))
            if not row:
                problems.append({"variant_id": vid, "code": "unavailable"})
                continue
            if row["stock_quantity"] < qty:
                problems.append({"variant_id": vid, "code": "insufficient_stock", "available": row["stock_quantity"]})
            lines.append({"variant_id": vid, "product_id": row["product_id"], "title": row["title"], "slug": row["slug"],
                          "variant_name": row["variant_name"], "image_url": row["image_url"], "quantity": min(qty, 99),
                          "unit_price_minor": row["price"], "available": row["stock_quantity"]})
        totals = compute_cart(lines, flat_shipping_minor=settings["flat_shipping_minor"],
                              free_shipping_threshold_minor=settings["free_shipping_threshold_minor"])
        return totals, problems

    async def store_quote(self, ctx):
        ws, settings = await self._store()
        totals, problems = await self._price_lines(ws, settings, self.json_body(ctx).get("items"))
        return HttpResponse(200, {"data": {**totals, "problems": problems, "valid": not problems}})

    async def store_checkout(self, ctx, principal):
        ws, settings = await self._store()
        body = self.json_body(ctx)
        key = ctx.request.headers.get("idempotency-key", "")
        if not IDEMPOTENCY_RE.match(key):
            raise self.invalid([{"field": "Idempotency-Key", "code": "header_required"}])
        import hashlib

        request_hash = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()
        existing = await self.db.first(
            "SELECT id, order_number, status, total_minor, request_hash FROM orders WHERE workspace_id = ? "
            "AND customer_clerk_user_id = ? AND idempotency_key = ?", (ws, principal.user_id, key))
        if existing:
            stored = existing.pop("request_hash", None)
            if stored and stored != request_hash:
                raise ApiError(409, "idempotency.key_reused", "Idempotency-Key sudah dipakai untuk pesanan yang berbeda.")
            return HttpResponse(200, {"data": {**existing, "replayed": True}})
        contact = body.get("contact") if isinstance(body.get("contact"), dict) else {}
        address = body.get("address") if isinstance(body.get("address"), dict) else {}
        cv, av = Validator(contact), Validator(address)
        clean_contact = {"name": cv.text("name", required=True, max_len=120), "phone": cv.text("phone", required=True, min_len=8, max_len=20),
                         "email": cv.text("email", max_len=200)}
        if clean_contact["phone"] and not re.fullmatch(r"\+?[0-9 -]{8,20}", clean_contact["phone"]):
            cv.errors.append({"field": "phone", "code": "invalid_phone"})
        clean_address = {k: av.text(k, required=True, max_len=200 if k == "line1" else 80) for k in
                         ("line1", "district", "city", "province")}
        clean_address["postal_code"] = av.text("postal_code", required=True, min_len=5, max_len=5)
        if clean_address["postal_code"] and not clean_address["postal_code"].isdigit():
            av.errors.append({"field": "postal_code", "code": "digits_5"})
        errors = [{**e, "field": f"contact.{e['field']}"} for e in cv.errors] + \
                 [{**e, "field": f"address.{e['field']}"} for e in av.errors]
        if errors:
            raise self.invalid(errors)
        totals, problems = await self._price_lines(ws, settings, body.get("items"))
        if problems:
            raise ApiError(409, "cart.invalid", "Sebagian produk tidak tersedia atau stok tidak cukup.", {"problems": problems})
        expected = body.get("expected_total_minor")
        if expected is not None and expected != totals["total_minor"]:
            raise ApiError(409, "cart.price_changed", "Harga berubah. Periksa kembali keranjang Anda.",
                           {"total_minor": totals["total_minor"]})
        oid = new_id("ord")
        number = f"ZOV-{time.strftime('%y%m%d', time.gmtime())}-{secrets.token_hex(3).upper()}"
        stmts = [("INSERT INTO orders (id, workspace_id, order_number, customer_clerk_user_id, status, payment_status, payment_mode, "
                  "subtotal_minor, shipping_minor, total_minor, contact_json, shipping_address_json, idempotency_key, request_hash) "
                  "VALUES (?, ?, ?, ?, 'pending_payment', 'awaiting', 'manual', ?, ?, ?, ?, ?, ?, ?)",
                  (oid, ws, number, principal.user_id, totals["subtotal_minor"], totals["shipping_minor"], totals["total_minor"],
                   json.dumps(clean_contact), json.dumps(clean_address), key, request_hash))]
        for line in totals["lines"]:
            # Conditional decrement: violates CHECK (stock >= 0) if stock changed concurrently -> whole batch rolls back.
            stmts.append(("UPDATE product_variants SET stock_quantity = stock_quantity - ? WHERE workspace_id = ? AND id = ?",
                          (line["quantity"], ws, line["variant_id"])))
            stmts.append(("INSERT INTO order_items (id, workspace_id, order_id, product_id, variant_id, title, variant_name, quantity, "
                          "unit_price_minor, line_total_minor) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                          (new_id("itm"), ws, oid, line["product_id"], line["variant_id"], line["title"], line["variant_name"],
                           line["quantity"], line["unit_price_minor"], line["line_total_minor"])))
        stmts.append(("INSERT INTO order_events (id, workspace_id, order_id, from_status, to_status, actor_id, note) "
                      "VALUES (?, ?, ?, NULL, 'pending_payment', ?, 'Pesanan dibuat oleh pelanggan')",
                      (new_id("oev"), ws, oid, f"customer:{principal.user_id}")))
        stmts.append(("INSERT INTO fulfillments (id, workspace_id, order_id, status) VALUES (?, ?, ?, 'unassigned')",
                      (new_id("ful"), ws, oid)))
        stmts.append(self.audit_statement(ctx, ws, "order.created", "order", oid,
                                          {"order_number": number, "total_minor": totals["total_minor"], "payment_mode": "manual"}))
        stmts.append(("INSERT INTO customer_profiles (workspace_id, clerk_user_id, full_name, phone, addresses_json) VALUES (?, ?, ?, ?, ?) "
                      "ON CONFLICT(workspace_id, clerk_user_id) DO UPDATE SET updated_at = excluded.updated_at",
                      (ws, principal.user_id, clean_contact["name"], clean_contact["phone"], json.dumps([clean_address]))))
        try:
            await self.db.batch(stmts)
        except ConstraintViolation:
            raise ApiError(409, "cart.invalid", "Stok berubah saat checkout. Silakan coba lagi.")
        return HttpResponse(201, {"data": {"id": oid, "order_number": number, "status": "pending_payment",
                                           "payment_status": "awaiting", "payment_mode": "manual",
                                           "subtotal_minor": totals["subtotal_minor"], "shipping_minor": totals["shipping_minor"],
                                           "total_minor": totals["total_minor"],
                                           "payment_note": "Pembayaran online belum aktif. Tim ZOVRENA akan menghubungi Anda untuk konfirmasi pembayaran."}})

    async def store_profile(self, principal):
        ws, _ = await self._store()
        row = await self.db.first("SELECT full_name, phone, addresses_json, updated_at FROM customer_profiles WHERE workspace_id = ? "
                                  "AND clerk_user_id = ?", (ws, principal.user_id))
        data = {"user_id": principal.user_id, "full_name": "", "phone": "", "addresses": []}
        if row:
            data.update(full_name=row["full_name"], phone=row["phone"], addresses=_loads(row["addresses_json"], []))
        return HttpResponse(200, {"data": data})

    async def store_profile_save(self, ctx, principal):
        ws, _ = await self._store()
        body = self.json_body(ctx)
        v = Validator(body)
        name = v.text("full_name", max_len=120, min_len=0) or ""
        phone = v.text("phone", max_len=20, min_len=0) or ""
        addresses = body.get("addresses", [])
        if not isinstance(addresses, list) or len(addresses) > 5 or not all(
                isinstance(a, dict) and all(isinstance(x, str) and len(x) <= 200 for x in a.values()) for a in addresses):
            v.errors.append({"field": "addresses", "code": "max_5_objects"})
        if v.errors:
            raise self.invalid(v.errors)
        await self.db.batch([(
            "INSERT INTO customer_profiles (workspace_id, clerk_user_id, full_name, phone, addresses_json) VALUES (?, ?, ?, ?, ?) "
            "ON CONFLICT(workspace_id, clerk_user_id) DO UPDATE SET full_name = excluded.full_name, phone = excluded.phone, "
            "addresses_json = excluded.addresses_json, updated_at = strftime('%Y-%m-%dT%H:%M:%fZ', 'now')",
            (ws, principal.user_id, name, phone, json.dumps(addresses)))])
        return await self.store_profile(principal)

    async def store_orders(self, principal):
        ws, _ = await self._store()
        rows = await self.db.all(
            "SELECT o.id, o.order_number, o.status, o.payment_status, o.total_minor, o.created_at, f.status AS fulfillment_status "
            "FROM orders o LEFT JOIN fulfillments f ON f.workspace_id = o.workspace_id AND f.order_id = o.id "
            "WHERE o.workspace_id = ? AND o.customer_clerk_user_id = ? ORDER BY o.created_at DESC LIMIT 100", (ws, principal.user_id))
        return HttpResponse(200, {"data": rows})

    async def _own_order(self, ws, principal, oid):
        o = await self.db.first("SELECT * FROM orders WHERE workspace_id = ? AND id = ? AND customer_clerk_user_id = ?",
                                (ws, oid, principal.user_id))
        if not o:
            raise ApiError(404, "resource.not_found", "Pesanan tidak ditemukan.")
        return o

    async def store_order(self, principal, oid):
        ws, _ = await self._store()
        o = await self._own_order(ws, principal, oid)
        items = await self.db.all("SELECT title, variant_name, quantity, unit_price_minor, line_total_minor FROM order_items "
                                  "WHERE workspace_id = ? AND order_id = ?", (ws, oid))
        events = await self.db.all("SELECT to_status, created_at FROM order_events WHERE workspace_id = ? AND order_id = ? "
                                   "ORDER BY created_at, id", (ws, oid))
        f = await self.db.first("SELECT status, courier, tracking_number FROM fulfillments WHERE workspace_id = ? AND order_id = ?", (ws, oid))
        order = {k: o[k] for k in ("id", "order_number", "status", "payment_status", "payment_mode", "subtotal_minor",
                                   "shipping_minor", "total_minor", "created_at")}
        order["shipping_address"] = _loads(o["shipping_address_json"], {})
        tracking = None
        if f and f["tracking_number"] and o["status"] in ("shipped", "delivered", "completed"):
            tracking = {"courier": f["courier"], "tracking_number": f["tracking_number"]}
        return HttpResponse(200, {"data": {"order": order, "items": items, "timeline": events, "tracking": tracking}})

    async def store_order_cancel(self, ctx, principal, oid):
        ws, _ = await self._store()
        o = await self._own_order(ws, principal, oid)
        if o["status"] != "pending_payment":
            raise ApiError(409, "order.not_cancellable",
                           "Pesanan yang sudah dibayar tidak dapat dibatalkan sendiri. Hubungi dukungan untuk refund.")
        stmts = [("UPDATE orders SET status = 'cancelled', payment_status = 'void', updated_at = strftime('%Y-%m-%dT%H:%M:%fZ', 'now') "
                  "WHERE workspace_id = ? AND id = ? AND status = 'pending_payment'", (ws, oid)),
                 ("INSERT INTO order_events (id, workspace_id, order_id, from_status, to_status, actor_id, note) VALUES "
                  "(?, ?, ?, 'pending_payment', 'cancelled', ?, 'Dibatalkan pelanggan')", (new_id("oev"), ws, oid, f"customer:{principal.user_id}"))]
        for item in await self.db.all("SELECT variant_id, quantity FROM order_items WHERE workspace_id = ? AND order_id = ?", (ws, oid)):
            stmts.append(("UPDATE product_variants SET stock_quantity = stock_quantity + ? WHERE workspace_id = ? AND id = ?",
                          (item["quantity"], ws, item["variant_id"])))
        stmts.append(self.audit_statement(ctx, ws, "order.cancelled_by_customer", "order", oid, {}))
        await self.db.batch(stmts)
        return HttpResponse(200, {"data": {"id": oid, "status": "cancelled"}})
