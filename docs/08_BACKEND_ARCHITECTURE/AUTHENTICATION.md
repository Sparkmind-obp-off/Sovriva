# Authentication

| Field | Value |
|---|---|
| Document ID | ZOV-08-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Builds on existing `src/zovrena/security/auth.py` (VERIFIED: extracts Bearer or `__session`, requires authorized parties, fails closed, never decodes JWT itself) and `docs/CLERK_INTEGRATION.md`.

## Verifier design (proposed, pending spike)
1. Preferred: networkless verification with Clerk JWT public key (PEM in secret `CLERK_JWT_KEY`) using Web Crypto `crypto.subtle.verify` (RS256) via Pyodide JS interop.
2. Validate: alg == RS256, signature, `iss` == configured issuer, `exp`/`nbf` with 5 s skew, `azp` in `CLERK_AUTHORIZED_PARTIES`, `sid` present.
3. Map `sub` -> `workspace_members.clerk_user_id`.
4. Cache imported key per isolate.

Customers: Clerk customer sign-in is optional (guest checkout); order access by signed order token (HMAC, secret `ORDER_TOKEN_SECRET`) for guests.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |
| SRC-017 | [Clerk Docs - Manual JWT verification](https://clerk.com/docs/guides/sessions/manual-jwt-verification) | NOT VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [16_SECURITY_GOVERNANCE/AUTHENTICATION_AND_AUTHORIZATION.md](../16_SECURITY_GOVERNANCE/AUTHENTICATION_AND_AUTHORIZATION.md)
- [15_API_CONTRACTS/API_AUTHENTICATION.md](../15_API_CONTRACTS/API_AUTHENTICATION.md)

## Related requirements

FR-001

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
