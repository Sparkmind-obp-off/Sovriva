# Release Criteria

| Field | Value |
|---|---|
| Document ID | ZOV-05-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Release | Functional | Quality | Governance |
|---|---|---|---|
| MVP-1 | All MVP-1 Must FR ACs pass | Unit+API+graph tests green on CPython and pywrangler dev; no Critical/High security findings | Owner approves staging deployment and D1 migration |
| MVP-2 | All MVP-2 Must FR ACs pass; >= 1 approved product | Accessibility AA on storefront; p95 targets met on staging | Owner approves production deployment + DNS |
| Pilot | All Pilot Must FR ACs pass | E2E purchase flow passes with payment sandbox; incident runbook rehearsed | Legal review done; payment provider approved; supplier readiness; GO_LIVE_READINESS signed |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md](../18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md)
- [21_ROADMAP/GO_LIVE_READINESS.md](../21_ROADMAP/GO_LIVE_READINESS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
