# Data Validation

| Field | Value |
|---|---|
| Document ID | ZOV-10-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Layer | Validation |
|---|---|
| Database | CHECK constraints (length, enums, non-negative money, json_valid), FKs, UNIQUE (existing pattern) |
| Domain | State transitions, business rules BR-R* |
| API | Schema validation (types, lengths, formats), size limits |
| Agent | Structured output schemas for LLM results; evidence provenance validation |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md](../05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
