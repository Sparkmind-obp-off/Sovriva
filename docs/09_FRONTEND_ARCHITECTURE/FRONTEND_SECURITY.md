# Frontend Security

| Field | Value |
|---|---|
| Document ID | ZOV-09-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Strict CSP (no inline scripts except hashed; allow Clerk domains explicitly).
- Escape all user/provider content; never render agent or provider HTML unsanitized.
- No secrets in frontend bundles; only Clerk publishable key.
- SameSite=Lax cookies; CSRF protection for cookie-authenticated store writes (token or same-origin check).
- Subresource integrity for any CDN script.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md](../16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
