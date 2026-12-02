# Integration Testing

| Field | Value |
|---|---|
| Document ID | ZOV-18-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Apply all migrations to local D1; run repository tests (CRUD, workspace filters, composite FK errors).
- R2 local: upload/download/delete media with size and mime validation.
- Audit+change atomic batch: inject failure in second statement -> nothing persisted.
- Idempotency table behaviour.
- Fixtures per SEED_AND_FIXTURE_POLICY.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/SEED_AND_FIXTURE_POLICY.md](../10_DATA_ARCHITECTURE/SEED_AND_FIXTURE_POLICY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
