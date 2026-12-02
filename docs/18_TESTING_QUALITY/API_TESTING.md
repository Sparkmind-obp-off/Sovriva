# API Testing

| Field | Value |
|---|---|
| Document ID | ZOV-18-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Contract tests against OpenAPI for every endpoint in 15_API_CONTRACTS.
- Permission matrix test: for each endpoint x role -> expected 2xx/403/404.
- Error model conformance (code, correlation_id).
- Idempotency: duplicate keys replay; key reuse with different body -> 422.
- Pagination/cursor correctness.
- Storefront never returns non-published products.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [15_API_CONTRACTS/OPENAPI_STRATEGY.md](../15_API_CONTRACTS/OPENAPI_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
