# Agent Metrics

| Field | Value |
|---|---|
| Document ID | ZOV-19-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | AI Systems Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Metric | Definition |
|---|---|
| Agent task success | runs completed (not failed/halted) / runs started, per workflow |
| Human approval rate | approved / decided approvals originating from agent recommendations |
| Recommendation agreement | recommendation == human decision / decided |
| Provider cost per operation | sum(est_cost_minor) / runs (unknown pricing reported separately) |
| Evidence rejection rate | rejected evidence / collected evidence |
| Draft acceptance (WF-04/05) | drafts sent/published with minor or no edits / drafts produced |
| Unapproved spend | must be Rp0 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENT_EVALUATION.md](../11_AGENTIC_AI/AGENT_EVALUATION.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
