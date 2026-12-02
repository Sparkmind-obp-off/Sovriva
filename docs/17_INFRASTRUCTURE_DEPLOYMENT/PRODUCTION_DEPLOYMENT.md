# Production Deployment (manual, BYOK)

| Field | Value |
|---|---|
| Document ID | ZOV-17-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Explicit owner approval in writing (conversation or approval record).
2. Staging verified for the same commit.
3. Backup D1 export if migrations.
4. Apply migrations (approved).
5. `uv run pywrangler deploy` (API Worker) - owner account via API token configured locally or in the BYOK deploy panel.
6. Deploy static assets (Pages or Workers assets) if changed.
7. Smoke tests; watch logs 30 min.
8. Record deployment log entry.
9. No GitHub Actions; no automatic deploys.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md](../16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md)
- [17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md](ROLLBACK_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
