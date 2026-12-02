# Service Blueprint

| Field | Value |
|---|---|
| Document ID | ZOV-04-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Layer | Discover | Buy | Pay | Fulfil | Deliver | Support |
|---|---|---|---|---|---|---|
| Customer actions | Browse/search | Cart, checkout | Pay VA/QRIS/e-wallet | Waits | Tracks, receives | Asks, returns |
| Frontstage | Storefront pages | Checkout form | Payment status page | Status notices | Tracking page | Support form, policy page |
| Backstage (people) | Operator curates catalog | - | Admin reviews anomalies | Operator forwards order to supplier | Operator enters AWB, handles exceptions | Operator replies; owner approves refunds |
| Backstage (agents) | WF-01 research, WF-04 copy | - | - | - | WF-08 exception triage | WF-05 reply drafts |
| Support systems | D1 catalog, R2 media | D1 cart/order | Payment provider webhook | Supplier channel (manual) | Courier tracking (manual/link) | D1 tickets, approvals |
| Evidence/metrics | PDP views | Checkout rate | Paid rate | Ship time | On-time % | Resolution time, refund rate |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/CUSTOMER_JOURNEY.md](CUSTOMER_JOURNEY.md)
- [20_OPERATIONS/COMMERCE_OPERATIONS.md](../20_OPERATIONS/COMMERCE_OPERATIONS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
