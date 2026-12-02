"""Deterministic, explainable product-candidate scoring.

All criterion inputs use a 0..100 scale. Higher raw values are favourable for
 demand and margin, but unfavourable for competition pressure, shipping risk,
 and return risk. Unresolved compliance flags fail the compliance criterion.

The initial rubric uses equal weights as a transparent baseline. A score is
never an approval: it only prioritizes candidates for human review.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


CENT = Decimal("0.01")


@dataclass(frozen=True, slots=True)
class ProductScoreInput:
    demand_signal: int
    competition_pressure: int
    margin_potential: int
    shipping_risk: int
    return_risk: int
    unresolved_compliance_flags: int


@dataclass(frozen=True, slots=True)
class CriterionScore:
    name: str
    score: int
    explanation: str


@dataclass(frozen=True, slots=True)
class ProductScoreResult:
    score: Decimal
    recommendation: str
    criteria: tuple[CriterionScore, ...]


def _validate_rating(name: str, value: int) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 100:
        raise ValueError(f"{name} must be an integer between 0 and 100")


def score_product(inputs: ProductScoreInput) -> ProductScoreResult:
    """Return a deterministic score and criterion-level explanations.

    Equal weighting is provisional. No threshold can approve or publish a
    product; the result is always a recommendation for human review.
    """
    ratings = (
        ("demand_signal", inputs.demand_signal),
        ("competition_pressure", inputs.competition_pressure),
        ("margin_potential", inputs.margin_potential),
        ("shipping_risk", inputs.shipping_risk),
        ("return_risk", inputs.return_risk),
    )
    for name, value in ratings:
        _validate_rating(name, value)

    flags = inputs.unresolved_compliance_flags
    if isinstance(flags, bool) or not isinstance(flags, int) or flags < 0:
        raise ValueError("unresolved_compliance_flags must be a non-negative integer")

    criteria = (
        CriterionScore("demand", inputs.demand_signal,
                       f"Demand signal rating: {inputs.demand_signal}/100; higher is stronger."),
        CriterionScore("competition", 100 - inputs.competition_pressure,
                       f"Competition pressure: {inputs.competition_pressure}/100; lower pressure scores higher."),
        CriterionScore("margin", inputs.margin_potential,
                       f"Margin potential rating: {inputs.margin_potential}/100; higher is stronger."),
        CriterionScore("shipping", 100 - inputs.shipping_risk,
                       f"Shipping risk: {inputs.shipping_risk}/100; lower risk scores higher."),
        CriterionScore("returns", 100 - inputs.return_risk,
                       f"Return risk: {inputs.return_risk}/100; lower risk scores higher."),
        CriterionScore("compliance", 100 if flags == 0 else 0,
                       "No unresolved compliance flags." if flags == 0
                       else f"{flags} unresolved compliance flag(s); human review required."),
    )
    average = (Decimal(sum(item.score for item in criteria)) / Decimal(len(criteria))).quantize(
        CENT, rounding=ROUND_HALF_UP
    )
    recommendation = (
        "promising_for_human_review" if average >= Decimal("70")
        else "needs_further_validation"
    )
    return ProductScoreResult(average, recommendation, criteria)
