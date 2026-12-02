# Order Operations

| Field | Value |
|---|---|
| Document ID | ZOV-20-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Operations Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
stateDiagram-v2
  [*] --> pending_payment
  pending_payment --> paid: verified webhook
  pending_payment --> cancelled: expired
  paid --> processing: forwarded to supplier
  processing --> shipped: AWB entered
  shipped --> delivered
  delivered --> completed: return window closed
  paid --> cancellation_requested: (approval required)
  cancellation_requested --> refunded: owner approves refund
  delivered --> return_requested
  return_requested --> refunded: owner approves
  return_requested --> completed: rejected after review
```
SLA (proposal): forward paid orders to supplier within 4 business hours; AWB within 1 business day.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [15_API_CONTRACTS/ORDER_API.md](../15_API_CONTRACTS/ORDER_API.md)

## Related requirements

FR-025, FR-032, FR-033

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
