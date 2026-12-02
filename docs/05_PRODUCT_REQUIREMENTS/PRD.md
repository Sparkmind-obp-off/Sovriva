# Product Requirements Document

| Field | Value |
|---|---|
| Document ID | ZOV-05-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## PRD-001 Purpose
Define what ZOVRENA Ops (internal) and ZOVRENA Store (customer) must do for MVP-1, MVP-2 and Pilot.

## PRD-002 Goals
Business objectives BO-01..BO-06 (01_BRAND_BUSINESS/BUSINESS_VISION.md). North Star: Weekly PFO.

## PRD-003 Users
Operators (owner, admin, operator, analyst) and customers (visitor, shopper, customer) - see 04_CUSTOMER_EXPERIENCE personas.

## PRD-004 Scope summary
| Release | Functional requirements |
|---|---|
| MVP-1 | FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-027, FR-040 |
| MVP-2 | FR-007, FR-028, FR-029, FR-030, FR-031, FR-039 |
| Pilot | FR-024, FR-025, FR-026, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038 |

## PRD-005 Key constraints
Rp0-first; human approval for sensitive actions; Python-first Cloudflare Workers; LangGraph sole orchestrator; mock-first providers; no CI/CD; manual owner-approved deployment.

## PRD-006 Success criteria
All Must FRs of a release pass their acceptance criteria (ACCEPTANCE_CRITERIA.md) and release criteria (RELEASE_CRITERIA.md).

## PRD-007 Out of scope
02_PRODUCT_STRATEGY/PRODUCT_SCOPE.md.

## PRD-008 Dependencies
Owner-provided Clerk instance; Cloudflare account (D1/R2); compatibility spike results; legal review and payment provider approval for Pilot.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](FUNCTIONAL_REQUIREMENTS.md)
- [05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md](NON_FUNCTIONAL_REQUIREMENTS.md)
- [02_PRODUCT_STRATEGY/MVP_DEFINITION.md](../02_PRODUCT_STRATEGY/MVP_DEFINITION.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
