"""Deterministic unit economics, cart totals and pricing scenarios.

All money is integer minor units (IDR). Percentages are basis points (bps,
10000 = 100%). Decimal with ROUND_HALF_UP is used for every proportional
amount; no floats touch money.
"""
from __future__ import annotations

from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from typing import Iterable

BPS = Decimal(10000)
ONE = Decimal(1)


def _int(value, name: str, *, minimum: int = 0, maximum: int = 10**13) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be an integer between {minimum} and {maximum}")
    return value


def _share(amount: int, bps: int) -> int:
    return int((Decimal(amount) * Decimal(bps) / BPS).quantize(ONE, rounding=ROUND_HALF_UP))


def _ratio_bps(part: int, whole: int) -> int | None:
    if whole <= 0:
        return None
    return int((Decimal(part) * BPS / Decimal(whole)).quantize(ONE, rounding=ROUND_HALF_UP))


def calculate_unit_economics(
    *,
    selling_price_minor: int,
    supplier_cost_minor: int,
    shipping_cost_minor: int = 0,
    packaging_cost_minor: int = 0,
    other_cost_minor: int = 0,
    discount_minor: int = 0,
    marketplace_fee_bps: int = 0,
    payment_fee_bps: int = 0,
    return_reserve_bps: int = 0,
    fixed_costs_minor: int = 0,
) -> dict:
    price = _int(selling_price_minor, "selling_price_minor", minimum=1)
    supplier = _int(supplier_cost_minor, "supplier_cost_minor")
    shipping = _int(shipping_cost_minor, "shipping_cost_minor")
    packaging = _int(packaging_cost_minor, "packaging_cost_minor")
    other = _int(other_cost_minor, "other_cost_minor")
    discount = _int(discount_minor, "discount_minor", maximum=price)
    mf = _int(marketplace_fee_bps, "marketplace_fee_bps", maximum=10000)
    pf = _int(payment_fee_bps, "payment_fee_bps", maximum=10000)
    rr = _int(return_reserve_bps, "return_reserve_bps", maximum=10000)
    fixed = _int(fixed_costs_minor, "fixed_costs_minor")
    if mf + pf + rr >= 10000:
        raise ValueError("combined fee and reserve rates must be below 100%")

    net_revenue = price - discount
    marketplace_fee = _share(net_revenue, mf)
    payment_fee = _share(net_revenue, pf)
    return_reserve = _share(net_revenue, rr)
    unit_costs = supplier + shipping + packaging + other
    variable_costs = unit_costs + marketplace_fee + payment_fee + return_reserve
    gross_profit = net_revenue - supplier
    contribution = net_revenue - variable_costs

    keep_ratio = (BPS - Decimal(mf + pf + rr)) / BPS
    breakeven_net = int((Decimal(unit_costs) / keep_ratio).quantize(ONE, rounding=ROUND_CEILING))
    if fixed == 0:
        breakeven_units = 0
    elif contribution > 0:
        breakeven_units = int((Decimal(fixed) / Decimal(contribution)).quantize(ONE, rounding=ROUND_CEILING))
    else:
        breakeven_units = None

    return {
        "selling_price_minor": price,
        "discount_minor": discount,
        "net_revenue_minor": net_revenue,
        "supplier_cost_minor": supplier,
        "shipping_cost_minor": shipping,
        "packaging_cost_minor": packaging,
        "other_cost_minor": other,
        "marketplace_fee_minor": marketplace_fee,
        "payment_fee_minor": payment_fee,
        "return_reserve_minor": return_reserve,
        "variable_costs_minor": variable_costs,
        "gross_profit_minor": gross_profit,
        "gross_margin_bps": _ratio_bps(gross_profit, net_revenue),
        "contribution_minor": contribution,
        "contribution_margin_bps": _ratio_bps(contribution, net_revenue),
        "breakeven_price_minor": breakeven_net + discount,
        "fixed_costs_minor": fixed,
        "breakeven_units": breakeven_units,
        "profitable": contribution > 0,
    }


def price_scenarios(base: dict, prices: Iterable[int]) -> list[dict]:
    rows = []
    for price in list(prices)[:10]:
        result = calculate_unit_economics(**{**base, "selling_price_minor": price})
        rows.append({k: result[k] for k in ("selling_price_minor", "contribution_minor",
                                            "contribution_margin_bps", "profitable")})
    return rows


def compute_cart(lines: list[dict], *, flat_shipping_minor: int, free_shipping_threshold_minor: int | None) -> dict:
    """lines: [{"unit_price_minor": int, "quantity": int, ...}] -> totals (validated)."""
    subtotal = 0
    for line in lines:
        qty = _int(line["quantity"], "quantity", minimum=1, maximum=99)
        unit = _int(line["unit_price_minor"], "unit_price_minor", minimum=1)
        line["line_total_minor"] = unit * qty
        subtotal += line["line_total_minor"]
    shipping = _int(flat_shipping_minor, "flat_shipping_minor") if lines else 0
    if free_shipping_threshold_minor is not None and subtotal >= free_shipping_threshold_minor:
        shipping = 0
    return {"lines": lines, "subtotal_minor": subtotal, "shipping_minor": shipping,
            "total_minor": subtotal + shipping}
