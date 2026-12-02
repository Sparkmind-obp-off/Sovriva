# Secret Management

| Field | Value |
|---|---|
| Document ID | ZOV-16-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Secret | Purpose | Where | Owner action |
|---|---|---|---|
| CLERK_SECRET_KEY | Clerk backend API (only if needed) | wrangler secret | Set per env |
| CLERK_JWT_KEY | JWT verification public key (not secret but kept with config) | secret or var | Set |
| CLERK_AUTHORIZED_PARTIES | Allowed origins | var | Set |
| ORDER_TOKEN_SECRET | HMAC for guest order tokens | wrangler secret | Generate 32+ bytes |
| PII_ENCRYPTION_KEY | AES-GCM key for *_enc fields | wrangler secret | Generate; rotation plan |
| TAVILY_API_KEY, FIRECRAWL_API_KEY, SERPAPI_API_KEY, TINYFISH_API_KEY | Providers (disabled) | wrangler secret | Only after activation approval |
| PAYMENT_SERVER_KEY, PAYMENT_WEBHOOK_SECRET | Payments (Pilot) | wrangler secret | After approval |

Local: `.dev.vars` (gitignored - VERIFIED). `.env.example` contains only empty placeholders (VERIFIED). Rotation on any suspected exposure.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [17_INFRASTRUCTURE_DEPLOYMENT/SECRETS_AND_BINDINGS.md](../17_INFRASTRUCTURE_DEPLOYMENT/SECRETS_AND_BINDINGS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
