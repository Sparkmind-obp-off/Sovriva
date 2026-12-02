# Production Change Policy

| Field | Value |
|---|---|
| Document ID | ZOV-16-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. No GitHub Actions / CI/CD (owner constraint).
2. All production changes are executed manually by the owner (or by an agent only with explicit per-change approval in conversation).
3. Before deploy: tests green locally, release checklist, backup for migrations.
4. Deploy to staging first; owner verifies; then production.
5. Record deployment version id and commit SHA in a deployment log (docs or audit).
6. Rollback plan written before deploy (ROLLBACK_STRATEGY).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md](../17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
