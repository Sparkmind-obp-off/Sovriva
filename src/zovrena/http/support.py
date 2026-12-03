"""Shared validation, readiness and metrics helpers for the API mixins."""
from __future__ import annotations

import re
import time
from datetime import datetime, timezone
from decimal import Decimal
from typing import Any

from ..commerce.pricing import calculate_unit_economics
from ..commerce.readiness import PublicationReadinessInput, evaluate_publication_readiness

SLUG_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,118}[a-z0-9])?$")
MAX_MONEY = 10**12

DEFAULT_SETTINGS = {
    "store_name": "ZOVRENA", "storefront_enabled": 0, "margin_floor_bps": 2000, "marketplace_fee_bps": 0,
    "payment_fee_bps": 0, "return_reserve_bps": 300, "flat_shipping_minor": 0,
    "free_shipping_threshold_minor": None, "freshness_hours": 72, "payment_mode": "manual", "agents_enabled": 1,
    "payment_instructions": "",
}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:120].strip("-") or "item"


def iso_to_dt(value: str | None) -> datetime | None:
    if not value:
        return None
    text = value.rstrip("Z")
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def iso_hours_ago(hours: int) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S.000Z", time.gmtime(time.time() - hours * 3600))


class Validator:
    """Collects field errors; methods return the cleaned value or None."""

    def __init__(self, body: dict, *, partial: bool = False):
        self.body, self.partial, self.errors = body, partial, []

    def present(self, key: str) -> bool:
        return key in self.body

    def _missing(self, key: str, required: bool) -> bool:
        if key not in self.body or self.body[key] is None:
            if required and not self.partial:
                self.errors.append({"field": key, "code": "required"})
            return True
        return False

    def text(self, key, *, required=False, max_len=200, min_len=1, multiline=False):
        if self._missing(key, required):
            return None
        value = self.body[key]
        if not isinstance(value, str) or not min_len <= len(value.strip()) <= max_len or (
                not multiline and ("\n" in value or "\r" in value)):
            self.errors.append({"field": key, "code": f"text_{min_len}_{max_len}"})
            return None
        return value.strip()

    def integer(self, key, *, required=False, minimum=0, maximum=MAX_MONEY):
        if self._missing(key, required):
            return None
        value = self.body[key]
        if isinstance(value, bool) or not isinstance(value, int) or not minimum <= value <= maximum:
            self.errors.append({"field": key, "code": f"int_{minimum}_{maximum}"})
            return None
        return value

    def boolean(self, key, *, required=False):
        if self._missing(key, required):
            return None
        if not isinstance(self.body[key], bool):
            self.errors.append({"field": key, "code": "boolean"})
            return None
        return self.body[key]

    def choice(self, key, options, *, required=False):
        if self._missing(key, required):
            return None
        if self.body[key] not in options:
            self.errors.append({"field": key, "code": "invalid_choice", "options": list(options)})
            return None
        return self.body[key]

    def url(self, key, *, required=False):
        value = self.text(key, required=required, max_len=500)
        if value is not None and (not value.startswith("https://") or " " in value):
            self.errors.append({"field": key, "code": "https_url_required"})
            return None
        return value

    def slug(self, key, *, required=False):
        value = self.text(key, required=required, max_len=120)
        if value is not None and not SLUG_RE.match(value):
            self.errors.append({"field": key, "code": "invalid_slug"})
            return None
        return value

    def url_list(self, key, *, max_items=10):
        if self._missing(key, False):
            return None
        value = self.body[key]
        if not isinstance(value, list) or len(value) > max_items or not all(
                isinstance(u, str) and u.startswith("https://") and " " not in u and len(u) <= 500 for u in value):
            self.errors.append({"field": key, "code": f"https_url_list_max_{max_items}"})
            return None
        return value

    def string_map(self, key, *, max_items=30):
        if self._missing(key, False):
            return None
        value = self.body[key]
        if not isinstance(value, dict) or len(value) > max_items or not all(
                isinstance(k, str) and isinstance(v, str) and 0 < len(k) <= 60 and len(v) <= 200 for k, v in value.items()):
            self.errors.append({"field": key, "code": f"string_map_max_{max_items}"})
            return None
        return {k.strip(): v.strip() for k, v in value.items()}


async def load_settings(db, workspace_id: str) -> dict:
    row = await db.first("SELECT * FROM workspace_settings WHERE workspace_id = ?", (workspace_id,))
    settings = dict(DEFAULT_SETTINGS)
    if row:
        settings.update({k: v for k, v in row.items() if k in DEFAULT_SETTINGS})
    return settings


async def product_readiness(db, workspace_id: str, product: dict, settings: dict, *, owner_approval: bool = False) -> dict:
    offers = await db.all(
        "SELECT o.id, o.supplier_cost_minor, o.shipping_cost_minor, o.checked_at, o.created_at, o.stock_quantity, "
        "s.status AS supplier_status, s.name AS supplier_name, s.id AS supplier_id FROM supplier_offers o "
        "JOIN suppliers s ON s.workspace_id = o.workspace_id AND s.id = o.supplier_id "
        "WHERE o.workspace_id = ? AND o.product_id = ? AND o.status NOT IN ('paused', 'rejected') "
        "ORDER BY COALESCE(o.checked_at, o.created_at) DESC", (workspace_id, product["id"]))
    variants = await db.all(
        "SELECT stock_quantity FROM product_variants WHERE workspace_id = ? AND product_id = ? AND status = 'active'",
        (workspace_id, product["id"]))
    approved = [o for o in offers if o["supplier_status"] == "approved"]
    offer = approved[0] if approved else (offers[0] if offers else None)
    price = product.get("price_minor")

    extra: list[str] = []
    if not price:
        extra.append("price_missing")
    if not variants:
        extra.append("active_variant_missing")
    elif sum(v["stock_quantity"] for v in variants) <= 0:
        extra.append("inventory_unavailable")
    if len((product.get("description") or "").strip()) < 30:
        extra.append("description_too_short")
    if not (product.get("shipping_info") or "").strip():
        extra.append("shipping_info_missing")
    if product.get("archived_at"):
        extra.append("product_archived")

    margin = None
    core: list[str] = []
    if offer and price:
        margin = calculate_unit_economics(
            selling_price_minor=price, supplier_cost_minor=offer["supplier_cost_minor"],
            shipping_cost_minor=offer["shipping_cost_minor"], marketplace_fee_bps=settings["marketplace_fee_bps"],
            payment_fee_bps=settings["payment_fee_bps"], return_reserve_bps=settings["return_reserve_bps"])
        checked = iso_to_dt(offer["checked_at"] or offer["created_at"]) or datetime.now(timezone.utc)
        now = datetime.now(timezone.utc)
        result = evaluate_publication_readiness(PublicationReadinessInput(
            supplier_approved=bool(approved), offer_checked_at=min(checked, now), now=now,
            contribution_margin_after_return_reserve_percent=Decimal(margin["contribution_margin_bps"] or 0) / 100,
            margin_floor_percent=Decimal(settings["margin_floor_bps"]) / 100,
            has_required_media=bool(product.get("image_url")),
            unresolved_compliance_flags=int(product.get("compliance_flags") or 0),
            owner_publication_approval=owner_approval))
        core = list(result.blockers)
    else:
        if not offer:
            core.append("supplier_offer_missing")
        if not approved:
            core.append("supplier_not_approved")
        if not product.get("image_url"):
            core.append("required_media_missing")
        if int(product.get("compliance_flags") or 0):
            core.append("unresolved_compliance_flags")
        if not owner_approval:
            core.append("owner_publication_approval_required")

    blockers = list(dict.fromkeys(extra + core))
    pre_approval = [b for b in blockers if b != "owner_publication_approval_required"]
    return {"eligible": not blockers, "ready_for_approval": not pre_approval, "blockers": blockers,
            "offer": ({k: offer[k] for k in ("id", "supplier_id", "supplier_name", "supplier_status",
                                             "supplier_cost_minor", "shipping_cost_minor", "checked_at")} if offer else None),
            "margin": margin, "margin_floor_bps": settings["margin_floor_bps"]}


async def workspace_metrics(db, workspace_id: str, settings: dict) -> dict:
    products = {r["status"]: r["n"] for r in await db.all(
        "SELECT status, COUNT(*) AS n FROM products WHERE workspace_id = ? AND archived_at IS NULL GROUP BY status",
        (workspace_id,))}
    orders = {r["status"]: r["n"] for r in await db.all(
        "SELECT status, COUNT(*) AS n FROM orders WHERE workspace_id = ? GROUP BY status", (workspace_id,))}
    revenue = await db.first(
        "SELECT COALESCE(SUM(total_minor), 0) AS revenue, COUNT(*) AS n FROM orders "
        "WHERE workspace_id = ? AND payment_status = 'received'", (workspace_id,))
    suppliers = {r["status"]: r["n"] for r in await db.all(
        "SELECT status, COUNT(*) AS n FROM suppliers WHERE workspace_id = ? GROUP BY status", (workspace_id,))}
    stale = await db.first(
        "SELECT COUNT(*) AS n FROM supplier_offers WHERE workspace_id = ? AND status NOT IN ('paused','rejected') "
        "AND COALESCE(checked_at, created_at) < ?", (workspace_id, iso_hours_ago(int(settings["freshness_hours"]))))
    approvals = await db.first(
        "SELECT COUNT(*) AS n FROM action_approvals WHERE workspace_id = ? AND status = 'pending'", (workspace_id,))
    runs = {r["status"]: r["n"] for r in await db.all(
        "SELECT status, COUNT(*) AS n FROM agent_runs WHERE workspace_id = ? GROUP BY status", (workspace_id,))}
    paid_orders = revenue["n"]
    return {
        "products_by_status": products, "products_total": sum(products.values()),
        "products_published": products.get("published", 0),
        "orders_by_status": orders, "orders_total": sum(orders.values()),
        "orders_pending_payment": orders.get("pending_payment", 0),
        "revenue_received_minor": revenue["revenue"], "paid_orders": paid_orders,
        "average_order_value_minor": (revenue["revenue"] // paid_orders) if paid_orders else None,
        "contribution_realized": None,
        "contribution_realized_note": "Belum tersedia: biaya aktual per pesanan belum direkam.",
        "suppliers_by_status": suppliers, "suppliers_approved": suppliers.get("approved", 0),
        "stale_offers": stale["n"], "pending_approvals": approvals["n"], "agent_runs_by_status": runs,
    }


def mask(value: Any) -> Any:
    if isinstance(value, str) and value:
        return value[:2] + "***"
    return value
