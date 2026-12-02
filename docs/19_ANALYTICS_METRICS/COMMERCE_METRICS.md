# Commerce Metrics

| Field | Value |
|---|---|
| Document ID | ZOV-19-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Metric | Definition | Formula | Source |
|---|---|---|---|
| Conversion rate | Share of storefront sessions with a paid order | paid_orders / sessions | analytics_events, orders |
| Average order value (AOV) | Mean paid order total excl. refunds | sum(total_minor of paid orders) / count(paid orders) | orders |
| Contribution margin | Revenue minus variable costs per order | sum(price - supplier - shipping - platform - payment - other - return_reserve) | order_items snapshots |
| Contribution margin % |  | contribution / revenue | orders |
| Refund rate | Share of delivered orders refunded (fully/partially) | refunded_orders / delivered_orders (window) | payment_references, returns |
| Return rate | Share of delivered orders with approved return | approved_returns / delivered_orders | return_requests |
| PFO | See NORTH_STAR.md | count(delivered, not refunded in window, contribution > 0) | orders |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [02_PRODUCT_STRATEGY/NORTH_STAR.md](../02_PRODUCT_STRATEGY/NORTH_STAR.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
