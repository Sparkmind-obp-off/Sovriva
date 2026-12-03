# LangChain dependency decision (implemented 2026-12-03)

**Status:** implemented on branch `feat/agent-architecture-hardening`. Based on measurements, not plans.

## What the code really used
Before this change, the only LangChain use in ZOVRENA code was `langchain_core.prompts.PromptTemplate`. It was used as an f-string formatter for deterministic narratives, and no model was ever called.

## Decision
1. `PromptTemplate` is replaced by `zovrena.agents.text.render`, which:
   - accepts identifier fields only;
   - rejects attribute/index access, conversions and format specs;
   - fails closed when a variable is missing;
   - inserts values verbatim, never re-templating them.
   For our templates, its output is byte-identical to the old renderer (`tests/test_text_render.py`).
2. **`langchain-core==0.3.86` stays pinned, but only as a transitive pin.** `langgraph==0.4.3` hard-requires it:
   - `langgraph.graph.state` imports `langchain_core.runnables`;
   - `langgraph-checkpoint` imports `langchain_core.load`.
   It appears as a required dependency in both `uv.lock` and the Pyodide `pylock.toml`. Removing the pin would not shrink the bundle (it is still vendored). It would only make the resolution less reproducible.
3. ZOVRENA code no longer imports `langchain_core` directly. A test asserts that running a workflow does not load `langchain_core.prompts`.
4. No new LangChain packages were added. A LangChain integration (for example a chat model) should be introduced only together with a real model adapter behind `ProviderGateway`. It should live in an optional module that is imported lazily.

## Evidence (CPython 3.13, pinned versions, 3 runs)
| Measurement | Value |
|---|---|
| `import langgraph.graph` | ~490–525 ms (loads 69 `langchain_core.*` modules anyway) |
| additional `PromptTemplate` import | +22 ms, +31 modules (now avoided) |
| Worker bundle (pywrangler dev) | 22,411.82 KiB total / 22,103.33 KiB vendored (before: "22.4 MB") — unchanged |
