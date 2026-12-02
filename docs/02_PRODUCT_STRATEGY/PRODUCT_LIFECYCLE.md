# Product (SKU) Lifecycle

| Field | Value |
|---|---|
| Document ID | ZOV-02-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Catalog state machine (aligned with `products.status` CHECK in migration 0001)
```mermaid
stateDiagram-v2
  [*] --> candidate
  candidate --> researching: research request (FR-008)
  researching --> review: recommendation ready
  researching --> rejected: insufficient evidence
  review --> approved: human approval (FR-016)
  review --> rejected: human rejection
  approved --> published: readiness gate + approval (FR-017)
  published --> paused: stale offer / supplier issue / manual
  paused --> published: re-approval
  published --> rejected: retire
  rejected --> candidate: re-open (owner)
```

## Transition rules
| From -> To | Who | Preconditions |
|---|---|---|
| candidate -> researching | operator+ | Research request created |
| researching -> review | system (WF-01) | Score + recommendation + evidence count >= 3 |
| review -> approved | owner/admin | Approval decision with note |
| approved -> published | owner/admin | FR-017 readiness checks all green |
| published -> paused | operator+ or system (WF-06) | Reason code required |
| paused -> published | owner/admin | Fresh offer; readiness re-check |
Kill criteria (proposal): paused SKU with < 1 PFO in 4 weeks after publication -> retire review.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md](../05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md)
- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](../10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md)

## Related requirements

FR-006, FR-016, FR-017

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
