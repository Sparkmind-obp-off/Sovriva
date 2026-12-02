# Commerce Operating Model

| Field | Value |
|---|---|
| Document ID | ZOV-01-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Operating loop
```mermaid
flowchart LR
  R[Research products] --> Q[Qualify suppliers] --> M[Margin analysis] --> A{Human approval}
  A -->|approved| L[List / publish] --> O[Orders] --> F[Supplier fulfils] --> D[Delivery] --> S[Support & returns] --> X[Analytics] --> R
  A -->|rejected| R
```

## Responsibilities (RACI-lite)
| Activity | Owner | Admin | Operator | Agent |
|---|---|---|---|---|
| Category strategy | A/R | C | C | Suggests (WF-01) |
| Product research | A | C | R | Collects/scores (WF-01) |
| Supplier qualification decision | A | R | R (prepares) | Summarizes (WF-02) |
| Pricing | A/R | C | R (proposes) | Calculates (WF-03 deterministic) |
| Publication | A | R | R (requests) | Drafts copy (WF-04) |
| Order handling | I | A | R | Flags exceptions (WF-08) |
| Refunds | A/R | C | R (prepares) | None |
| Customer support | I | A | R | Drafts replies (WF-05) |
A = accountable, R = responsible, C = consulted, I = informed.

## Cadence (proposal)
Daily: approval queue, stale offers, order exceptions. Weekly: PFO review, supplier scorecard, research pipeline. Monthly: category review and cost report.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [20_OPERATIONS/COMMERCE_OPERATIONS.md](../20_OPERATIONS/COMMERCE_OPERATIONS.md)
- [20_OPERATIONS/OWNER_CONTROL_PLAYBOOK.md](../20_OPERATIONS/OWNER_CONTROL_PLAYBOOK.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
