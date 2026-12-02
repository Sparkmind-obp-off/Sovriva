# Funnel Analysis

| Field | Value |
|---|---|
| Document ID | ZOV-19-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
flowchart LR
  A[session_started] --> B[pdp_viewed] --> C[cart_item_added] --> D[checkout_started] --> E[order_created] --> F[payment_succeeded] --> G[order_delivered] --> H[not refunded = PFO]
```
Breakdowns: channel (utm/referrer), category, device. Drop-off review weekly.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [19_ANALYTICS_METRICS/EVENT_TAXONOMY.md](EVENT_TAXONOMY.md)

## Related requirements

FR-024

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
