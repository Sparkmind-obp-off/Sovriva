# Rollback Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-17-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Code: `npx wrangler rollback` / deployments to previous version (100 most recent versions retained, SRC-004).
- Data: migrations are forward-only; rollback by restore from export or Time Travel (verify availability).
- Feature flags (AGENTS_ENABLED, PROVIDER_MODE, maintenance flag) for fast disable without deploy.
- Rollback decision owner-led; recorded in incident log.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md](../10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
