# Authentication and Authorization

| Field | Value |
|---|---|
| Document ID | ZOV-16-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Authentication: 08_BACKEND_ARCHITECTURE/AUTHENTICATION.md (Clerk, fail-closed boundary existing). Authorization: membership-based RBAC (ROLE_PERMISSION_MATRIX.md) + resource rules + approval policy. Clerk proves identity only; it never grants owner/admin automatically (existing CLERK_INTEGRATION.md).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [08_BACKEND_ARCHITECTURE/AUTHORIZATION.md](../08_BACKEND_ARCHITECTURE/AUTHORIZATION.md)

## Related requirements

FR-001, FR-003, FR-004

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
