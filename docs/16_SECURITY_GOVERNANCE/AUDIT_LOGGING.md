# Audit Logging

| Field | Value |
|---|---|
| Document ID | ZOV-16-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Table audit_events (VERIFIED schema): id, workspace_id, actor_id, action, resource_type, resource_id, correlation_id, details_json, created_at.
- Append-only by application (no UPDATE/DELETE paths); retention per DATA_RETENTION.
- details_json holds before/after summaries with redaction.
- Actor formats: `user:<clerk_id>`, `agent:<WF>:<run_id>` (on behalf of starter), `system:<job>`.
- Denials recorded (rate-limited per actor to avoid flooding).
- Audit written in the same D1 batch as the change.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [15_API_CONTRACTS/ADMIN_API.md](../15_API_CONTRACTS/ADMIN_API.md)

## Related requirements

FR-022

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
