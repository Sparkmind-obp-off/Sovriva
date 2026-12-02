# Acceptance Testing

| Field | Value |
|---|---|
| Document ID | ZOV-18-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Each FR has a test case TC-xxx covering all its ACs.

| Test case | FR | Acceptance criteria covered | Type |
|---|---|---|---|
| TC-001 | FR-001 | AC-001, AC-002 | Unit + API test with fake verifier; compatibility spike for real verifier |
| TC-002 | FR-002 | AC-003 | API + schema test |
| TC-003 | FR-003 | AC-004, AC-005 | API test + permission matrix test |
| TC-004 | FR-004 | AC-006, AC-007 | Parametrized permission-matrix test |
| TC-005 | FR-005 | AC-008 | Schema + API test |
| TC-006 | FR-006 | AC-009, AC-010 | State-machine unit test + API test |
| TC-007 | FR-007 | AC-011 | Integration test against local R2 (Miniflare) |
| TC-008 | FR-008 | AC-012 | API + graph test (mock providers) |
| TC-009 | FR-009 | AC-013 | Graph node unit test |
| TC-010 | FR-010 | AC-014 | Property/unit test |
| TC-011 | FR-011 | AC-015 | Existing schema test + API test |
| TC-012 | FR-012 | AC-016 | API + graph test |
| TC-013 | FR-013 | AC-017 | Unit + API test |
| TC-014 | FR-014 | AC-018 | Existing unit test `test_margin_is_deterministic` |
| TC-015 | FR-015 | AC-019 | API test |
| TC-016 | FR-016 | AC-020, AC-021 | API + graph resume test |
| TC-017 | FR-017 | AC-022 | API test |
| TC-018 | FR-018 | AC-023 | API test |
| TC-019 | FR-019 | AC-024 | Graph + API test |
| TC-020 | FR-020 | AC-025 | API test |
| TC-021 | FR-021 | AC-026 | Existing unit test + API test |
| TC-022 | FR-022 | AC-027 | API test |
| TC-023 | FR-023 | AC-028 | API + UI test |
| TC-024 | FR-024 | AC-029 | Unit test on aggregation |
| TC-025 | FR-025 | AC-030 | API test |
| TC-026 | FR-026 | AC-031 | Unit + API test |
| TC-027 | FR-027 | AC-032 | API test |
| TC-028 | FR-028 | AC-033 | API test |
| TC-029 | FR-029 | AC-034 | API test |
| TC-030 | FR-030 | AC-035 | API + UI test |
| TC-031 | FR-031 | AC-036 | API test |
| TC-032 | FR-032 | AC-037, AC-038 | API test |
| TC-033 | FR-033 | AC-039 | Webhook contract test |
| TC-034 | FR-034 | AC-040 | API test |
| TC-035 | FR-035 | AC-041 | API test |
| TC-036 | FR-036 | AC-042 | API test |
| TC-037 | FR-037 | AC-043 | API test |
| TC-038 | FR-038 | AC-044 | Graph test |
| TC-039 | FR-039 | AC-045 | Graph eval test |
| TC-040 | FR-040 | AC-046 | Graph unit test |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md](../05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md)
- [23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md](../23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
