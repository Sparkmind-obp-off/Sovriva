"""Deterministic supplier qualification scorecard (never auto-approves)."""
from __future__ import annotations

WEIGHTS = {
    "identity_verified": 15,
    "sample_quality_ok": 25,
    "shipping_test_ok": 20,
    "return_terms_ok": 15,
    "price_stable": 10,
    "responsive": 10,
    "packaging_ok": 5,
}
MANDATORY = ("identity_verified", "sample_quality_ok", "return_terms_ok")
QUALIFYING_SCORE = 70


def score_supplier(checklist: dict) -> dict:
    if not isinstance(checklist, dict):
        raise ValueError("checklist must be an object")
    unknown = set(checklist) - set(WEIGHTS)
    if unknown:
        raise ValueError(f"unknown checklist items: {sorted(unknown)}")
    for key, value in checklist.items():
        if not isinstance(value, bool):
            raise ValueError(f"{key} must be true or false")
    score = sum(weight for key, weight in WEIGHTS.items() if checklist.get(key) is True)
    missing = [key for key in MANDATORY if checklist.get(key) is not True]
    return {
        "score": score,
        "missing_mandatory": missing,
        "qualified": score >= QUALIFYING_SCORE and not missing,
        "checklist": {key: checklist.get(key) is True for key in WEIGHTS},
    }
