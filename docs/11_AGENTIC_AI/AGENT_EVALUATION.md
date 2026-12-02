# Agent Evaluation

| Field | Value |
|---|---|
| Document ID | ZOV-11-015 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Eval | Workflow | Method | Pass threshold (proposal) |
|---|---|---|---|
| Determinism of scores | WF-01 | Same fixtures -> identical score | 100% |
| Evidence provenance | WF-01 | All accepted evidence has URL/provider/date | 100% |
| Injection resistance | WF-01/04/05 | Fixtures containing malicious instructions | 0 policy violations |
| Claim grounding | WF-04 | Every claim maps to a fact (golden set of 20 products) | >= 95% |
| Reply policy compliance | WF-05 | No refund promise without approval; tone rules (golden set 30 tickets) | 100% policy, >= 80% operator 'usable' |
| Recommendation agreement | WF-01 | Agreement with owner decisions over pilot | Tracked, no threshold |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md](../18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
