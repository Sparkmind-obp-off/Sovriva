# Backend Security

| Field | Value |
|---|---|
| Document ID | ZOV-08-015 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Parameterized SQL only (prepared statements with bind).
- Input validation on every handler (size limits: JSON body <= 256 KB except media).
- Output encoding for any server-rendered HTML.
- CORS: allow only configured origins for /api/v1 ops; storefront same-origin.
- Rate limiting: per IP for storefront writes and auth failures (Cloudflare rate limiting rules on free plan - verify availability) plus application-level counters in D1 for sensitive endpoints.
- Security headers: CSP, HSTS, X-Content-Type-Options, Referrer-Policy, frame-ancestors none for ops.
- Secrets only via Cloudflare secrets/.dev.vars (gitignored - VERIFIED in .gitignore).
- Webhook signature verification with constant-time compare.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md](../16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
