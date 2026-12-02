# Cloudflare Python Workers — Agent Runtime Compatibility Record

**Decision:** Python-first Cloudflare Workers remains the target. LangGraph is the sole orchestration engine. LangChain is a supporting integration layer only.

## Verified upstream evidence (reviewed 2026-12-02)

1. Cloudflare documents Python Workers as a first-class Python runtime with support for Workers bindings, including D1, R2, Queues, Workflows, Durable Objects, Workers AI, and package installation through the Pyodide/PyEmscripten model.
   - https://developers.cloudflare.com/workers/languages/python/
   - https://developers.cloudflare.com/workers/languages/python/packages/

2. Cloudflare's `cloudflare/langchain-cloudflare` repository publishes integrations for LangChain and LangGraph, including `langchain-cloudflare` and `langgraph-checkpoint-cloudflare-d1`.
   - https://github.com/cloudflare/langchain-cloudflare

3. The D1 checkpointer package documents `WorkerCloudflareD1Saver`, which uses the Worker's D1 binding directly and supports `graph.ainvoke(...)` / `graph.astream(...)` inside Python Workers.
   - https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1

4. The same package explicitly documents that synchronous `graph.invoke(...)` is not usable inside Python Workers because LangGraph's synchronous Pregel loop requires a real thread pool. Use async graph entry points only in Workers.

5. The upstream integration changelog documents Pyodide-specific packaging workarounds for LangGraph dependencies, including namespace-package fixes and pure-Python stubs for dependencies that do not currently have usable Pyodide wheels. Therefore, a normal `pip install langgraph` or a successful CPython test is not sufficient proof of Worker compatibility.
   - https://github.com/cloudflare/langchain-cloudflare/blob/main/CHANGELOG.md

## Implementation rules

- Use `StateGraph` and async `ainvoke` / `astream` only in Python Workers.
- Use `WorkerCloudflareD1Saver` for D1-backed graph checkpointing after the package compatibility spike passes.
- Keep graph nodes async-compatible and avoid thread/process pools.
- Do not assume every LangChain community integration works in Pyodide.
- Pin exact versions and lock dependencies before deployment.
- Prefer Cloudflare's maintained integration packages and examples over hand-written compatibility shims.
- Do not copy upstream stub implementations blindly; review licenses, package versions, and whether each stub is safe for the specific SOVRIVA feature.
- The initial mock domain workflow remains usable without LangGraph so that business logic tests do not require model or provider access.

## Required compatibility spike

Before adding LangGraph packages to production dependencies:

1. Create a minimal Python Worker using the current `pyproject.toml` and `pywrangler`.
2. Add a tiny `StateGraph` with two deterministic nodes and verify `await graph.ainvoke(...)`.
3. Add a D1 binding and verify the upstream `WorkerCloudflareD1Saver` can checkpoint and resume a graph.
4. Verify the exact pinned LangGraph, langchain-core, checkpoint, and Cloudflare integration packages with the upstream Pyodide packaging procedure.
5. Confirm local `pywrangler dev` and a non-production manual deployment both work.
6. Confirm no provider API key, paid model, hosted LangGraph service, VPS, or paid Cloudflare upgrade is required for this test.
7. Record package versions, compatibility date, binding names, known limitations, and test results.

## Current SOVRIVA status

- Architecture decision: selected.
- Deterministic domain primitives and mock provider registry: added.
- LangGraph runtime integration: pending compatibility spike.
- D1 checkpointing: pending compatibility spike.
- LangChain model/tool integrations: pending a specific use case and compatibility check.
- Live external providers: disabled.
