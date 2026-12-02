# Human Approval Policy

| Field | Value |
|---|---|
| Document ID | ZOV-16-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Action | Approver | Evidence required | Mechanism |
|---|---|---|---|
| Production deployment | Owner | Release checklist | Manual (owner runs wrangler) |
| Database migration (staging/prod) | Owner | Migration diff + backup | Manual |
| Destructive data operation | Owner | Scope + backup | Manual + audit |
| Paid resource / plan upgrade | Owner | Pricing URL + cap | Approval record |
| Provider activation | Owner | PROVIDER_COST_POLICY items | approval_requests (provider_policy) |
| External communication (suppliers, customers bulk, marketplaces) | Owner/admin | Message content | Approval or manual send |
| Marketplace publication | Owner | Readiness checklist | Manual in seller centre |
| Product publication (own store) | Owner/admin | FR-017 checks | approval_requests (publication) |
| Price changes | Owner | Diff + margin | approval_requests (price_change) |
| Financial transactions: refunds, payment captures, supplier purchases | Owner | Order + reason | approval_requests (refund) / manual |

Existing `docs/SECURITY_AND_APPROVALS.md` list is fully covered.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [22_DECISION_RECORDS/ADR-008-human-approval.md](../22_DECISION_RECORDS/ADR-008-human-approval.md)
- [12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md](../12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md)

## Related requirements

FR-015, FR-016, FR-017, FR-020, FR-021, FR-037

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
