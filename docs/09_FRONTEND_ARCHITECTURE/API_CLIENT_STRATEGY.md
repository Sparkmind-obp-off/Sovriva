# API Client Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-09-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Typed client generated from the OpenAPI document (15_API_CONTRACTS/OPENAPI_STRATEGY.md).
- Adds `Authorization: Bearer <Clerk token>` (getToken()) and `X-Correlation-Id`; adds `Idempotency-Key` per form instance for mutations.
- Maps API error model codes to UI messages (CONTENT_AND_MICROCOPY).
- 401 -> re-auth flow; 403 -> permission message; 409 -> refresh prompt; 429 -> backoff.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [15_API_CONTRACTS/API_OVERVIEW.md](../15_API_CONTRACTS/API_OVERVIEW.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
