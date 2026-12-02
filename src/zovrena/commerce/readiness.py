"""Fail-closed publication readiness checks for supplier-fulfilled products.

This is a pure domain gate. It does not publish products, create approvals, or
perform external actions. The caller must persist and audit the human decision.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal


OFFER_FRESHNESS_WINDOW = timedelta(hours=72)


@dataclass(frozen=True, slots=True)
class PublicationReadinessInput:
    supplier_approved: bool
    offer_checked_at: datetime
    now: datetime
    contribution_margin_after_return_reserve_percent: Decimal
    margin_floor_percent: Decimal
    has_required_media: bool
    unresolved_compliance_flags: int
    owner_publication_approval: bool


@dataclass(frozen=True, slots=True)
class PublicationReadiness:
    eligible: bool
    blockers: tuple[str, ...]


def _require_aware_utc(value: datetime, field_name: str) -> datetime:
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field_name} must be a timezone-aware datetime")
    return value.astimezone(timezone.utc)


def evaluate_publication_readiness(
    inputs: PublicationReadinessInput,
) -> PublicationReadiness:
    """Evaluate every mandatory publication gate without side effects."""
    checked_at = _require_aware_utc(inputs.offer_checked_at, "offer_checked_at")
    now = _require_aware_utc(inputs.now, "now")

    if inputs.now < inputs.offer_checked_at:
        # The instant comparison is valid for aware datetimes, including offsets.
        raise ValueError("offer_checked_at cannot be in the future")

    if isinstance(inputs.unresolved_compliance_flags, bool) or not isinstance(
        inputs.unresolved_compliance_flags, int
    ) or inputs.unresolved_compliance_flags < 0:
        raise ValueError("unresolved_compliance_flags must be a non-negative integer")

    margin = Decimal(inputs.contribution_margin_after_return_reserve_percent)
    floor = Decimal(inputs.margin_floor_percent)
    if not margin.is_finite() or not floor.is_finite():
        raise ValueError("margin values must be finite decimals")
    if floor < 0:
        raise ValueError("margin_floor_percent cannot be negative")

    blockers: list[str] = []
    if not inputs.supplier_approved:
        blockers.append("supplier_not_approved")
    if now - checked_at >= OFFER_FRESHNESS_WINDOW:
        blockers.append("supplier_offer_stale")
    if margin < floor:
        blockers.append("margin_below_policy_floor")
    if not inputs.has_required_media:
        blockers.append("required_media_missing")
    if inputs.unresolved_compliance_flags:
        blockers.append("unresolved_compliance_flags")
    if not inputs.owner_publication_approval:
        blockers.append("owner_publication_approval_required")

    return PublicationReadiness(eligible=not blockers, blockers=tuple(blockers))
