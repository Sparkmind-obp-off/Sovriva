# Category Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-02-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Status
**Categories are NOT selected.** This document defines how they will be selected (ADR-002 keeps category selection evidence-led).

## Category selection criteria
| Criterion | Weight | Measurement |
|---|---|---|
| Demand signal | 25 | Search/marketplace sold-count observations, trend direction (evidence with source/date) |
| Margin potential | 20 | Median contribution from >= 3 supplier offers (WF-03) |
| Competition intensity | 15 | Number of comparable listings, price dispersion |
| Fulfillment fit | 15 | Weight/volume, fragility, supplier availability in Java |
| Return risk | 10 | Size/fit sensitivity, defect likelihood |
| Regulatory burden | 10 | Certification requirements (SNI/BPOM/halal), restricted items |
| Brand fit | 5 | Consistency with curated, trustworthy positioning |
Categories scoring >= 65 proceed to SKU-level research.

## Candidate long-list for research (hypotheses only, no evidence yet)
Home & kitchen organization, personal everyday accessories (bags, bottles, tumblers), phone/desk accessories (non-electrical), household cleaning tools, stationery/work-from-home items. Each must pass the criteria above.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [03_MARKET_RESEARCH/CATEGORY_OPPORTUNITY_ANALYSIS.md](../03_MARKET_RESEARCH/CATEGORY_OPPORTUNITY_ANALYSIS.md)
- [03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md](../03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Owner preference or exclusion list for categories?
