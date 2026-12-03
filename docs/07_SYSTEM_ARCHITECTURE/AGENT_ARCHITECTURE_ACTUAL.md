# Agent architecture (actual implementation, 2026-12-03)

```
Browser/API → Python Worker (src/entry.py, Pyodide) → App router (RBAC, workspace scope, audit)
   └─ /agents/{wf}/runs, /agent-runs/{id}/resume
        → engine.run_workflow (LangGraph StateGraph, lazy import)
             ├─ nodes: deterministic Python (pricing, scoring, supplier scorecard, order rules)
             ├─ narratives: zovrena.agents.text (no LLM)
             ├─ tools: read-only, per-workflow allowlist (Deps.tool → ToolPermissionError)
             │     └─ web_search → ProviderGateway (default-deny, mock)
             └─ checkpointer: D1CheckpointSaver (hydrate → run → flush)
        → single D1 batch: agent_runs + agent_checkpoints + langgraph_* + research/approval + audit
```

| Responsibility | Owner |
|---|---|
| Orchestration, routing, state transitions, checkpoint semantics | LangGraph 0.4.3 |
| Money, margins, scores, permissions, order/inventory invariants, approvals | Deterministic Python (`zovrena.commerce`, `security.authz`, `http.ops`) |
| Text | `zovrena.agents.text` (deterministic) |
| LangChain | Transitive dependency of LangGraph only; no direct use |
| External capabilities | `ProviderGateway` + adapters (mock only) |
| Persistence | Cloudflare D1 (migrations 0001–0003) |
| Hosting | Cloudflare Python Worker `zovrena-api` (manual, owner-controlled deploy) |

## Runtime compatibility matrix
| Item | CPython tests | Pyodide (`pywrangler dev`, local D1) |
|---|---|---|
| langgraph 0.4.3 / langchain-core 0.3.86 / langgraph-checkpoint 2.0.21 (msgpack) | ✅ | ✅ (same versions in `pylock.toml`) |
| Six workflows | ✅ | ✅ |
| D1CheckpointSaver flush/hydrate | ✅ (SQLite) | ✅ (D1 binding, base64 text params) |
| Cross-runtime checkpoint (CPython write → Pyodide resume) | — | ✅ |
| Local tooling note | — | `compatibility_date` 2026-12-02 needs wrangler ≥ 4.170 locally. The older cached workerd only supported 2026-11-30. |
