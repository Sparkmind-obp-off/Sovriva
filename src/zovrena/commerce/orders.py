"""Order state machine (deterministic). Financial transitions are separated.

- Manual operator transitions: MANUAL_TRANSITIONS.
- ``paid`` is reachable only by recording a received payment (owner/admin).
- ``refunded`` is reachable only through an approved refund request.
"""
from __future__ import annotations

MANUAL_TRANSITIONS: dict[str, frozenset[str]] = {
    "pending_payment": frozenset({"cancelled"}),
    "paid": frozenset({"processing"}),
    "processing": frozenset({"shipped"}),
    "shipped": frozenset({"delivered"}),
    "delivered": frozenset({"completed"}),
    "completed": frozenset(),
    "cancelled": frozenset(),
    "refunded": frozenset(),
}
REFUNDABLE = frozenset({"paid", "processing", "shipped", "delivered"})
FULFILLABLE = frozenset({"paid", "processing"})


def can_transition(current: str, target: str) -> bool:
    return target in MANUAL_TRANSITIONS.get(current, frozenset())


def restores_stock(current: str, target: str) -> bool:
    return current == "pending_payment" and target == "cancelled"
