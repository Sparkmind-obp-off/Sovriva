# Agent Coordination

| Field | Value |
|---|---|
| Document ID | ZOV-11-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Coordination is graph structure, not agents messaging each other: WF-01 calls WF-02 as a subgraph and WF-03 as a function node.
- No multi-agent chat loops, no supervisor LLM routing in MVP; routing is deterministic conditional edges.
- Concurrency: one active run per (workspace, research request); further requests return the existing run (idempotency).
- Cross-workflow communication via domain services and approvals, never via shared mutable agent memory.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/SUBGRAPH_STRATEGY.md](../12_LANGGRAPH/SUBGRAPH_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
