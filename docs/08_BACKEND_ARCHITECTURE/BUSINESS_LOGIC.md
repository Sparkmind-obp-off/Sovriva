# Business Logic

| Field | Value |
|---|---|
| Document ID | ZOV-08-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Implements BUSINESS_RULES BR-R01..BR-R15.

## Margin (existing, VERIFIED by tests)
`calculate_margin()` uses Decimal with ROUND_HALF_UP, rejects negative values and zero price. Proposed changes: accept integer minor units at the boundary; add return_reserve and fee rates in basis points.

## Readiness gate (FR-017)
```python
checks = [
  product.status == "approved",
  supplier.status == "approved",
  not offer.is_stale(now, settings.freshness_hours),
  margin.contribution_margin_bps >= settings.margin_floor_bps,
  media_count >= 1,
  not product.compliance_flags_blocking,
]
```
All checks evaluated (not short-circuited) to return the complete failing list.

## Scoring (FR-010)
Pure function `score(evidence, margin, flags) -> ScoreBreakdown` (03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md](../05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md)

## Related requirements

FR-010, FR-014, FR-017

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
