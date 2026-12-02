# Implementation Acceptance Matrix

| Field | Value |
|---|---|
| Document ID | ZOV-23-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Status values: NOT STARTED / IN PROGRESS / PASS / FAIL. Existing code partially satisfies FR-014 (margin) and FR-021 (default-off providers) at domain level only (APIs missing).

| FR | Release | ACs | Test case | Implementation status | Evidence |
|---|---|---|---|---|---|
| FR-001 | MVP-1 | AC-001, AC-002 | TC-001 | PARTIAL (boundary only) | tests/test_auth_boundary.py |
| FR-002 | MVP-1 | AC-003 | TC-002 | NOT STARTED | - |
| FR-003 | MVP-1 | AC-004, AC-005 | TC-003 | NOT STARTED | - |
| FR-004 | MVP-1 | AC-006, AC-007 | TC-004 | NOT STARTED | - |
| FR-005 | MVP-1 | AC-008 | TC-005 | NOT STARTED | - |
| FR-006 | MVP-1 | AC-009, AC-010 | TC-006 | NOT STARTED | - |
| FR-007 | MVP-2 | AC-011 | TC-007 | NOT STARTED | - |
| FR-008 | MVP-1 | AC-012 | TC-008 | NOT STARTED | - |
| FR-009 | MVP-1 | AC-013 | TC-009 | NOT STARTED | - |
| FR-010 | MVP-1 | AC-014 | TC-010 | NOT STARTED | - |
| FR-011 | MVP-1 | AC-015 | TC-011 | NOT STARTED | - |
| FR-012 | MVP-1 | AC-016 | TC-012 | NOT STARTED | - |
| FR-013 | MVP-1 | AC-017 | TC-013 | NOT STARTED | - |
| FR-014 | MVP-1 | AC-018 | TC-014 | PARTIAL (domain only) | tests/test_domain.py::test_margin_is_deterministic |
| FR-015 | MVP-1 | AC-019 | TC-015 | NOT STARTED | - |
| FR-016 | MVP-1 | AC-020, AC-021 | TC-016 | NOT STARTED | - |
| FR-017 | MVP-1 | AC-022 | TC-017 | NOT STARTED | - |
| FR-018 | MVP-1 | AC-023 | TC-018 | NOT STARTED | - |
| FR-019 | MVP-1 | AC-024 | TC-019 | NOT STARTED | - |
| FR-020 | MVP-1 | AC-025 | TC-020 | NOT STARTED | - |
| FR-021 | MVP-1 | AC-026 | TC-021 | PARTIAL (domain only) | tests/test_domain.py::ProviderPolicyTests |
| FR-022 | MVP-1 | AC-027 | TC-022 | NOT STARTED | - |
| FR-023 | MVP-1 | AC-028 | TC-023 | NOT STARTED | - |
| FR-024 | Pilot | AC-029 | TC-024 | NOT STARTED | - |
| FR-025 | Pilot | AC-030 | TC-025 | NOT STARTED | - |
| FR-026 | Pilot | AC-031 | TC-026 | NOT STARTED | - |
| FR-027 | MVP-1 | AC-032 | TC-027 | NOT STARTED | - |
| FR-028 | MVP-2 | AC-033 | TC-028 | NOT STARTED | - |
| FR-029 | MVP-2 | AC-034 | TC-029 | NOT STARTED | - |
| FR-030 | MVP-2 | AC-035 | TC-030 | NOT STARTED | - |
| FR-031 | MVP-2 | AC-036 | TC-031 | NOT STARTED | - |
| FR-032 | Pilot | AC-037, AC-038 | TC-032 | NOT STARTED | - |
| FR-033 | Pilot | AC-039 | TC-033 | NOT STARTED | - |
| FR-034 | Pilot | AC-040 | TC-034 | NOT STARTED | - |
| FR-035 | Pilot | AC-041 | TC-035 | NOT STARTED | - |
| FR-036 | Pilot | AC-042 | TC-036 | NOT STARTED | - |
| FR-037 | Pilot | AC-043 | TC-037 | NOT STARTED | - |
| FR-038 | Pilot | AC-044 | TC-038 | NOT STARTED | - |
| FR-039 | MVP-2 | AC-045 | TC-039 | NOT STARTED | - |
| FR-040 | MVP-1 | AC-046 | TC-040 | NOT STARTED | - |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md](../05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md)
- [00_FOUNDATION/TRACEABILITY_MATRIX.md](../00_FOUNDATION/TRACEABILITY_MATRIX.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
