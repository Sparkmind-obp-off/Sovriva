# Product Opportunity Framework (SKU level)

| Field | Value |
|---|---|
| Document ID | ZOV-03-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

This framework is implemented as the deterministic scoring rubric in WF-01 (FR-010).

## Score (0-100)
| Criterion | Weight | Input | Deterministic rule (proposal) |
|---|---|---|---|
| Demand signal | 25 | Evidence items of type demand_signal | 0 if < 2 independent sources; scaled by source count and recency (<= 90 days) |
| Margin potential | 25 | WF-03 contribution % at target price | 0 if < floor; linear to 40% |
| Competition | 15 | Listing density, price dispersion | Higher dispersion + moderate density scores higher |
| Shipping risk | 10 | Weight, fragility flags | Penalty for > 2 kg or fragile |
| Return risk | 10 | Size-sensitivity, complaint themes | Penalty per risk flag |
| Compliance | 15 | Certification/restricted flags | Any blocking flag => total score capped at 0 and status needs_compliance_review |

## Recommendation thresholds
- >= 70: recommend approve (still requires human approval)
- 50-69: recommend more evidence
- < 50 or blocking flag: recommend reject

The LLM (if enabled) writes only the narrative explanation; it cannot change scores.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/NODE_CATALOG.md](../12_LANGGRAPH/NODE_CATALOG.md)
- [05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md](../05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md)

## Related requirements

FR-010

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
