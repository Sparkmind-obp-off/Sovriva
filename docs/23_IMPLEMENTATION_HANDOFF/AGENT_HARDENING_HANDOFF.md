# Agent architecture hardening — handoff (2026-12-03)

Branch: `feat/agent-architecture-hardening` (from `7949bf3`). **Not merged and not deployed.**

## Test evidence (all executed)
- `uv run --with pytest python -m pytest -q`: **173 passed, 119 subtests**. The baseline before this work was 122 passed / 91 subtests.
- Real runtime (`uv run pywrangler dev` + local D1 + `tools/e2e/jwks_server.py`):
  - `tools/e2e/e2e.py` (ops): 19/19
  - `tools/e2e/e2e_store.py` (storefront): 15/15
  - `tools/e2e/e2e_agents.py` (idempotency, checkpoints, resume in Pyodide): 16/16
- The browser UI test (`tools/e2e/ui_test.py`) was **not** re-run in this phase.

## Runtime measurements (local pywrangler dev; not production)
- Bundle: 22,411.82 KiB in total, 22,103.33 KiB of it vendored (unchanged).
- `/health` warm: ~20 ms. `store/products`: ~11 ms.
- First agent run in a fresh isolate: 3.58 s wall (engine 487 ms, the rest is the LangGraph import). Warm run: 0.04 s.
- Production CPU time was not measured.

## Deployment (owner approval required — NOT done)
1. Back up D1: `npx wrangler d1 export zovrena-production --remote --output backup-YYYY-MM-DD.sql`
2. Apply migration 0003 (additive only): `npx wrangler d1 migrations apply zovrena-production --remote`
3. Deploy: `uv sync --python 3.13 && uv run pywrangler deploy` (requires wrangler ≥ 4.170 for compatibility_date 2026-12-02)
4. Smoke test: `/health`, then one agent run.

**Rollback:**
- `wrangler rollback` to version `da6d0b80-23a4-4754-8c3d-2d1924faaaa2`.
- Migration 0003 is additive, and the old code ignores the new columns and tables, so no schema rollback is needed.
- Order: migrate first, then deploy. The new code requires 0003.

## Remaining work / risks
- **Interrupt via the API:** this needs a table-rebuild migration to allow `agent_runs.status='interrupted'`, plus a human approve/continue UI.
- **Resume button:** the ops console UI has no resume button yet. Only the API supports resume.
- **Concurrency:** concurrent resume/run races are covered by logic tests only; no real parallel load test was done.
- **Provider limits:** there is no D1-backed provider request counter yet. It is required before any live adapter, and no live adapters exist.
- **Unused capabilities:** `firecrawl` / `tinyfish` / model capabilities have no workflow consumer, so no adapters were built.
- **Old checkpoints:** native checkpoints of abandoned resumable runs stay in D1 indefinitely (no TTL cleanup yet).


## Update 2026-12-03 (release 2)
- Real provider adapters (TinyFish Search/Fetch, Tavily, Firecrawl; SerpApi pending credential), D1 quota, persistent audit,
  owner controls, research search/extract UI, idempotency request-hash conflict (409), manual payment instructions.
- Migration 0004 (additive). Tests: 203 passed / 127 subtests. Pyodide E2E: ops 19/19, store 15/15, agents 16/16.
- Local live verification (pywrangler dev): tinyfish_search, tavily, tinyfish_fetch, firecrawl = ok/live.
