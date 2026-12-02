# API Versioning

| Field | Value |
|---|---|
| Document ID | ZOV-15-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- URL major version `/api/v1` (existing meta endpoint reports api_version v1).
- Additive changes within v1; breaking changes -> v2 with 90-day overlap.
- Deprecation via `Deprecation` and `Sunset` headers.
- OpenAPI document versioned in repo.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [15_API_CONTRACTS/OPENAPI_STRATEGY.md](OPENAPI_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
