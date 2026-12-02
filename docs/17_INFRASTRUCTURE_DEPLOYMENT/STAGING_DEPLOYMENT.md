# Staging Deployment (manual)

| Field | Value |
|---|---|
| Document ID | ZOV-17-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Owner approval for staging deploy.
2. `uv run pytest` green.
3. `npx wrangler d1 migrations apply zovrena-core-staging --remote --env staging` (if new migrations, approved).
4. `uv run pywrangler deploy --env staging`.
5. Smoke: /health, /api/v1/meta, auth-required endpoint returns 401 without token.
6. Record version id + commit SHA.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md](PRODUCTION_DEPLOYMENT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
