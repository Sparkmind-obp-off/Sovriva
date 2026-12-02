# Backup and Recovery

| Field | Value |
|---|---|
| Document ID | ZOV-10-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Before any production migration: `wrangler d1 export zovrena-core --output=backup-YYYY-MM-DD.sql` by owner; store encrypted off-repo (never commit).
- Weekly export by owner during pilot (manual; no CI).
- D1 Time Travel point-in-time restore: duration on Free plan to be verified (SRC-005 lists it in limits; value not captured).
- R2: object versioning not assumed; media re-uploadable from source.
- Recovery objectives (proposal): RPO 24 h, RTO 4 h for pilot.
- Restore drill once before Pilot launch.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md](../17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Confirm D1 Time Travel retention on Free plan.
