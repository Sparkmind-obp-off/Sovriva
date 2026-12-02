# Edge and Routing Rules

| Field | Value |
|---|---|
| Document ID | ZOV-12-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| From | Condition (deterministic) | To |
|---|---|---|
| validate_input | error is not None | END (failed) |
| validate_input | else | plan_research |
| collect_evidence | usage >= budget | finalize (halted_budget) |
| validate_evidence | accepted >= 3 | evaluate_product |
| validate_evidence | accepted < 3 and replans < 2 and budget left | plan_research |
| validate_evidence | else | recommend (forces more_evidence) |
| await_decision | decision == more_evidence and replans < 3 | plan_research |
| await_decision | approved/rejected | apply_decision |
| any node | cancel flag set in agent_runs (checked at node start) | finalize (cancelled) |

Routing never depends on free-form LLM text; only on typed state fields.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/NODE_CATALOG.md](NODE_CATALOG.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
