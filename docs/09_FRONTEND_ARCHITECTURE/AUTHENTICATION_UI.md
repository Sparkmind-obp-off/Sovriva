# Authentication UI

| Field | Value |
|---|---|
| Document ID | ZOV-09-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Ops uses Clerk's hosted/embedded sign-in components (accessibility to be verified). Session token fetched per request. Store: guest by default; optional Clerk sign-in for account pages. Sign-out clears query cache. Environment badge always visible in Ops.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/AUTHENTICATION.md](../08_BACKEND_ARCHITECTURE/AUTHENTICATION.md)

## Related requirements

FR-001, FR-035

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
