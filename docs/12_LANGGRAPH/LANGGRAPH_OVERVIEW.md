# LangGraph Overview

| Field | Value |
|---|---|
| Document ID | ZOV-12-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

LangGraph is the single orchestration engine for WF-01, WF-02, WF-04, WF-05. Deterministic workflows (WF-03, WF-06, WF-07, WF-08) are plain services; WF-03 is called as a node.

Key verified facts:
- interrupt() requires a checkpointer and a thread_id; on resume the node restarts from its beginning (SRC-009).
- Inside Python Workers only `ainvoke`/`astream` work (SRC-008).
- WorkerCloudflareD1Saver persists checkpoints via the D1 binding (SRC-008).

No competing loop: no LangChain AgentExecutor, no hand-written while-loops for orchestration.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [12_LANGGRAPH/GRAPH_DESIGN.md](GRAPH_DESIGN.md)
- [22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md](../22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
