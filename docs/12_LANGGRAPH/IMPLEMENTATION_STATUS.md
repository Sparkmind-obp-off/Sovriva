# LangGraph implementation status (actual, 2026-12-03)

LangGraph 0.4.3 is the only orchestration engine. Six linear `StateGraph` workflows have conditional early exit on error and run with `ainvoke` only. LangGraph is imported lazily, the first time an agent runs.

| Workflow | Nodes | Tools (all read-only) |
|---|---|---|
| product_research | validate_input → collect_evidence → score_opportunity → analyze_margin → evaluate_supplier → recommend | web_search (via ProviderGateway, mock), supplier_read |
| listing_preparation | load_product → draft_listing → claim_check → readiness_check | catalog_read, readiness_read |
| supplier_evaluation | load_supplier → score_checklist | supplier_read |
| order_exception_analysis | collect_orders → apply_rules | orders_read |
| support_reply_draft | load_order → draft_reply | order_read |
| performance_analysis | collect_metrics → recommend | metrics_read |

## Changes in this phase
- **Narratives:** rendered by `zovrena.agents.text` instead of LangChain `PromptTemplate`.
- **product_research:** optional inputs are now strictly typed. Wrong types return terminal codes (`keyword_invalid`, `category_invalid`, `evidence_invalid`, `supplier_id_invalid`, `ratings_invalid`) instead of crashing. This bug was found by the Pyodide E2E.
- **Failure classes:**
  - Input and tool-permission errors are terminal and are never resumable.
  - An unexpected node exception (for example a provider outage) is raised through LangGraph, so the failed node stays *pending* in the checkpoint and the run is resumable.
- **Durable mode:** `run_workflow(..., saver=D1CheckpointSaver, thread_id=run_id, resume=?, interrupt_before=?)`.

## Checkpoint capability matrix
| Capability | Status | Notes |
|---|---|---|
| Snapshot history (`agent_checkpoints`) | Implemented, tested | One row per executed node, written in the same D1 batch as the run. Steps stay ordered across resumes. |
| Durable native checkpoint (`langgraph_checkpoints` / `langgraph_writes`) | Implemented, tested (SQLite + local D1 in Pyodide) | Uses LangGraph's own checkpointer protocol. Latest-only per (workspace, thread); kept only while the run is resumable. |
| Resume after failure | Implemented, tested | `POST /agent-runs/{id}/resume` re-runs only the pending node(s). Verified in Pyodide with a checkpoint produced under CPython. |
| Interrupt (pause before a node) | **Partial** | The engine supports it (`interrupt_before`, status `interrupted`, resume continues) and it is unit-tested. It is **not exposed via the API**: the `agent_runs.status` CHECK does not allow `interrupted`. |
| Error recovery for terminal errors | Not resumable by design | The user fixes the input and starts a new run. |
| Workspace isolation | Implemented, tested | Saver is bound to `workspace_id`; queries are workspace-scoped; FK has `ON DELETE CASCADE`. |
| Concurrency safety | Implemented, tested (logic) | Optimistic: (1) the checkpoint primary key plus deleting only the base checkpoint id, and (2) the `resume_count` guard. A conflict returns `409 agents.resume_conflict`. True parallel-request races were not load-tested. |
| Idempotent run creation | Implemented, tested | Optional `Idempotency-Key` header; unique index `(workspace_id, idempotency_key)`; replay returns 200 with `replayed: true`. |
| Subgraphs / `Send` fan-out | Not supported | Not used by any workflow; the saver rejects namespaces. |

## Why not an official checkpointer
`langgraph-checkpoint-sqlite` requires the `sqlite3`/`aiosqlite` driver, and the postgres checkpointer requires TCP drivers. D1 in a Python Worker is reachable only through the binding.

`D1CheckpointSaver` therefore subclasses LangGraph's `InMemorySaver` and works as **hydrate → run → flush**:
- The source of `InMemorySaver` is identical in CPython and in the Pyodide bundle (`langgraph-checkpoint==2.0.21`, now pinned).
- It uses a JSON-only serializer, so loading never reconstructs classes.
- Error writes are never stored.
- Each checkpoint is capped at 256 KiB; above that the run is downgraded to non-resumable.
