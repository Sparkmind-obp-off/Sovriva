# Product Metrics

| Field | Value |
|---|---|
| Document ID | ZOV-19-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Metric | Definition |
|---|---|
| Product profitability | Sum of contribution per SKU per period |
| PDP-to-cart rate | add_to_cart / pdp_views per SKU |
| Stale offers in published catalog | count(published products with stale offer) - target 0 |
| Research-to-decision time | median(approval decided_at - research created_at) |
| SKU kill rate | retired SKUs / published SKUs per quarter |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [02_PRODUCT_STRATEGY/PRODUCT_LIFECYCLE.md](../02_PRODUCT_STRATEGY/PRODUCT_LIFECYCLE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
