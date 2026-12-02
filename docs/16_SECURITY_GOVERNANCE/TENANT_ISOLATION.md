# Tenant Isolation

| Field | Value |
|---|---|
| Document ID | ZOV-16-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Every business table has workspace_id; composite FKs (workspace_id, id) prevent cross-workspace references (VERIFIED in 0001 + test_offer_cannot_cross_workspace_boundaries).
- Repositories require workspace_id parameter; no query without it (lint/test).
- Workspace resolved from verified membership, not client header.
- R2 keys prefixed by workspace.
- Agent runs and checkpoints scoped via agent_runs.workspace_id.
- Single-workspace in practice for ZOVRENA, but isolation kept for safety and future stores.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](../10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md)

## Related requirements

FR-004

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
