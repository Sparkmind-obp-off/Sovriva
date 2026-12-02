# API Authentication

| Field | Value |
|---|---|
| Document ID | ZOV-15-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Route group | Mechanism | Failure |
|---|---|---|
| /api/v1/* (ops) | Clerk session token: `Authorization: Bearer` or `__session` cookie (existing extract_session_token) | 401 auth.session_required / auth.session_invalid |
| /api/v1/storefront/* reads | None | - |
| /api/v1/storefront/* customer writes | Optional Clerk token or guest cart cookie + CSRF check; order access by signed order token | 401/403 |
| /api/v1/webhooks/{provider} | Provider signature | 401 webhook.signature_invalid |
| /health, /api/v1/meta | None | - |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/AUTHENTICATION.md](../08_BACKEND_ARCHITECTURE/AUTHENTICATION.md)

## Related requirements

FR-001, FR-033

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
