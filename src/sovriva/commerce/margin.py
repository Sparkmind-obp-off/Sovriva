"""Deterministic landed-cost and contribution-margin calculations."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


CENT = Decimal("0.01")


def money(value: Decimal | str | int) -> Decimal:
    amount = Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)
    if amount < 0:
        raise ValueError("money values cannot be negative")
    return amount


@dataclass(frozen=True, slots=True)
class MarginBreakdown:
    selling_price: Decimal
    supplier_cost: Decimal
    shipping_cost: Decimal
    platform_fee: Decimal
    payment_fee: Decimal
    other_cost: Decimal
    total_cost: Decimal
    contribution: Decimal
    contribution_margin_percent: Decimal


def calculate_margin(
    *,
    selling_price: Decimal | str | int,
    supplier_cost: Decimal | str | int,
    shipping_cost: Decimal | str | int = 0,
    platform_fee: Decimal | str | int = 0,
    payment_fee: Decimal | str | int = 0,
    other_cost: Decimal | str | int = 0,
) -> MarginBreakdown:
    price = money(selling_price)
    if price == 0:
        raise ValueError("selling_price must be greater than zero")
    supplier = money(supplier_cost)
    shipping = money(shipping_cost)
    platform = money(platform_fee)
    payment = money(payment_fee)
    other = money(other_cost)
    total = (supplier + shipping + platform + payment + other).quantize(CENT)
    contribution = (price - total).quantize(CENT)
    margin = (contribution / price * Decimal("100")).quantize(CENT, rounding=ROUND_HALF_UP)
    return MarginBreakdown(price, supplier, shipping, platform, payment, other, total, contribution, margin)
