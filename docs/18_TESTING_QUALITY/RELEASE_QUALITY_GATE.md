# Release Quality Gate

| Field | Value |
|---|---|
| Document ID | ZOV-18-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Gate | Criterion | Evidence |
|---|---|---|
| G1 Tests | All unit/schema/API/graph tests pass locally (CPython + pywrangler dev) | Test output attached to release note |
| G2 Coverage | Domain >= 90%; every Must FR has passing TC | Coverage report |
| G3 Security | No open Critical/High; secret scan clean | Checklist |
| G4 Accessibility | No axe serious/critical violations | Report |
| G5 Performance | NFR-004/005 met on staging | Metrics screenshot |
| G6 Docs | README + changed docs updated; ADRs for new decisions | Diff |
| G7 Approval | Owner sign-off | Approval record |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/RELEASE_CRITERIA.md](../05_PRODUCT_REQUIREMENTS/RELEASE_CRITERIA.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
