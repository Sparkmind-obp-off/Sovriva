# Seed and Fixture Policy

| Field | Value |
|---|---|
| Document ID | ZOV-10-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Fixtures are synthetic and clearly fake (e.g. 'Supplier Contoh A', example.com URLs).
- No real customer data in fixtures, staging or tests.
- Provider mock fixtures are deterministic JSON files under tests/fixtures/providers/.
- Seeds never run against production.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [18_TESTING_QUALITY/INTEGRATION_TESTING.md](../18_TESTING_QUALITY/INTEGRATION_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
