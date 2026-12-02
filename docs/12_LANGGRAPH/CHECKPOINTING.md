# Checkpointing

| Field | Value |
|---|---|
| Document ID | ZOV-12-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```python
from langgraph_checkpoint_cloudflare_d1.worker import WorkerCloudflareD1Saver  # candidate, SRC-008
checkpointer = WorkerCloudflareD1Saver(self.env.AGENT_DB)
graph = builder.compile(checkpointer=checkpointer)
config = {"configurable": {"thread_id": run_id}}
result = await graph.ainvoke(initial_state, config)   # never graph.invoke in Workers
```
- Setup (table creation) executed via an explicit migration-like step approved by owner, not at request time.
- Serialization: only JSON-serializable state (no class instances in interrupt payloads, SRC-009).
- Retention: delete_thread after 30 days terminal.
- Fallback if package fails spike: implement `BaseCheckpointSaver` over D1 binding (same table semantics).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [11_AGENTIC_AI/CHECKPOINTING_STRATEGY.md](../11_AGENTIC_AI/CHECKPOINTING_STRATEGY.md)
- [10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md](../10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
