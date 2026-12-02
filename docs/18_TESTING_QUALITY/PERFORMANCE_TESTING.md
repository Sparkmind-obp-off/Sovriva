# Performance Testing

| Field | Value |
|---|---|
| Document ID | ZOV-18-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Measure CPU ms per route on staging (Free plan 10 ms target for non-agent routes) - NFR-005.
- Storefront p95 latency < 500 ms with cache; ops p95 < 1 s.
- Agent step CPU and wall time per node (spike + staging).
- Lighthouse mobile for store pages (LCP < 2.5 s).
- Keep request volume within free quota during tests.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
