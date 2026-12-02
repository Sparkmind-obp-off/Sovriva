# Domain Event Model

| Field | Value |
|---|---|
| Document ID | ZOV-08-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Event | Emitted by | Consumers | Payload (key fields) |
|---|---|---|---|
| product.status_changed | catalog | audit, analytics, storefront cache purge | product_id, from, to, actor |
| research.completed | agents | approvals | research_id, score, recommendation |
| approval.decided | approvals | agents (resume), catalog/pricing | approval_id, decision, resource |
| offer.stale | WF-06 | catalog (pause), ops alerts | offer_id, checked_at |
| price.changed | pricing | storefront cache, audit | variant_id, old, new |
| order.created / order.paid / order.shipped / order.delivered | orders/fulfillment | notifications, analytics | order_id |
| provider.killed | providers | agents (halt) | provider_id, actor |

In MVP events are in-process (function calls within the same request) plus audit rows; an outbox table is introduced only if Queues are adopted.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [19_ANALYTICS_METRICS/EVENT_TAXONOMY.md](../19_ANALYTICS_METRICS/EVENT_TAXONOMY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
