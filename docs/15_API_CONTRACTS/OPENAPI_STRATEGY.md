# OpenAPI Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-15-015 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. Author `openapi/zovrena-v1.yaml` (OpenAPI 3.1) from these contracts at implementation start (design-first).
2. Contract tests validate handler responses against the schema.
3. Generate TypeScript client for the Ops SPA.
4. Document error codes as an enum.
5. Spec reviewed in PRs; no generation from runtime introspection required (keeps bundle small).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [09_FRONTEND_ARCHITECTURE/API_CLIENT_STRATEGY.md](../09_FRONTEND_ARCHITECTURE/API_CLIENT_STRATEGY.md)
- [18_TESTING_QUALITY/API_TESTING.md](../18_TESTING_QUALITY/API_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
