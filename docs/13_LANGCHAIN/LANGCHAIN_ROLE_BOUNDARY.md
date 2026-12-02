# LangChain Role Boundary

| Field | Value |
|---|---|
| Document ID | ZOV-13-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangChain Integration Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Concern | Owner |
|---|---|
| Workflow order, branching, loops | LangGraph |
| State, checkpoints, interrupts, resume | LangGraph |
| Retries at workflow level | LangGraph / adapters |
| Calling an LLM with a prompt and parsing structured output | LangChain (inside a LangGraph node) |
| Wrapping a provider as a callable tool | LangChain tool wrapper around our ProviderAdapter port (optional) |
| Agent executors / ReAct loops | **Forbidden** (would compete with LangGraph) |
| Memory classes | Not used (LangGraph state instead) |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [22_DECISION_RECORDS/ADR-006-langchain-supporting.md](../22_DECISION_RECORDS/ADR-006-langchain-supporting.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
