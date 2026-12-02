# Backend Implementation Plan

| Field | Value |
|---|---|
| Document ID | ZOV-23-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Step | Scope | Files | Tests | FRs |
|---|---|---|---|---|
| B1 | HTTP router, error model, correlation id | src/zovrena/http/* | router + error mapping tests | - |
| B2 | Clerk verifier (Web Crypto), authz matrix, /me | security/clerk_verifier.py, security/authz.py | auth/authz tests | FR-001, FR-003, FR-004 |
| B3 | Infra: D1 repo helper, idempotency, audit writer | infra/*, audit/* | integration | FR-022 |
| B4 | Workspaces, members, settings | identity/* | API | FR-002, FR-003, FR-027 |
| B5 | Catalog + suppliers + offers | catalog/*, suppliers/* | API + state machine | FR-005, FR-006, FR-011, FR-012, FR-013 |
| B6 | Pricing + approvals | pricing/*, approvals/* | unit + API | FR-014, FR-015, FR-016, FR-020 |
| B7 | Providers API, budgets, kill switch | providers/* | unit + API | FR-021, FR-040 |
| B8 | Storefront read + media | catalog/storefront.py, media | API | FR-007, FR-028..FR-031 |
| B9 | Orders, payments (sandbox), fulfillment, support, returns | orders/*, fulfillment/*, support/* | API + webhook contract | FR-025, FR-026, FR-032..FR-037 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md](../08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
