# Secrets and Bindings

| Field | Value |
|---|---|
| Document ID | ZOV-17-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Cloudflare Solutions Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Name | Type | Environments | Set by |
|---|---|---|---|
| DB | D1 binding | staging, production | wrangler.jsonc |
| AGENT_DB | D1 binding | staging, production | wrangler.jsonc |
| MEDIA | R2 binding | staging, production | wrangler.jsonc |
| AI | Workers AI binding (optional, disabled) | - | Only after approval |
| CLERK_SECRET_KEY / CLERK_JWT_KEY | secret | staging, production | `wrangler secret put` by owner |
| ORDER_TOKEN_SECRET, PII_ENCRYPTION_KEY | secret | staging, production | owner |
| Provider keys | secret | - | only after activation approval |

Never echo secrets in terminal history shared with others; never commit `.dev.vars`.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md](../16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
