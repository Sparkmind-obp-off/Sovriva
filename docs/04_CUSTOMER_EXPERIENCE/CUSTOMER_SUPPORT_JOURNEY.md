# Customer Support Journey

| Field | Value |
|---|---|
| Document ID | ZOV-04-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
flowchart TD
  A[Customer submits ticket SCR-C14] --> B[Ticket created, ref + SLA shown]
  B --> C{Linked to order?}
  C -->|yes| D[Load order + fulfillment context]
  C -->|no| E[General question]
  D --> F[WF-05 drafts reply - optional]
  E --> F
  F --> G[Operator edits and sends]
  G --> H{Resolved?}
  H -->|no, refund/return| I[Return request + approval FR-037]
  H -->|no, other| J[Escalate to admin]
  H -->|yes| K[Close + satisfaction check]
```
SLA proposal: first response within 1 business day; escalation after 2 business days.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [20_OPERATIONS/CUSTOMER_SUPPORT_OPERATIONS.md](../20_OPERATIONS/CUSTOMER_SUPPORT_OPERATIONS.md)

## Related requirements

FR-036, FR-037, FR-038

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
