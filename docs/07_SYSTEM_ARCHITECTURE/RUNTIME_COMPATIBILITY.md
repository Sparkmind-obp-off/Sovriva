# Runtime Compatibility (system level)

| Field | Value |
|---|---|
| Document ID | ZOV-07-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Principal Python Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

This document extends (does not replace) the existing `docs/RUNTIME_COMPATIBILITY.md`.

## Evidence-based findings
| Topic | Finding | Classification | Source |
|---|---|---|---|
| Python Workers maturity | Generally available since Sep 2026; first-class bindings incl. D1, R2, Queues, Workflows, Durable Objects | VERIFIED (vendor statement) | SRC-003 |
| Package support | Pure-Python + PyEmscripten wheels (PEP 783) + Pyodide-bundled packages; WebAssembly package support 'still in early stages' | VERIFIED | SRC-002 |
| HTTP clients / langchain | Cloudflare states openai, langchain, mcp run natively after upstream fetch-based HTTP client work | VERIFIED (vendor statement), NOT TESTED by us | SRC-003 |
| LangGraph in Workers | Only async entry points (ainvoke/astream); sync invoke fails: cannot start threads | VERIFIED (package README) | SRC-008 |
| D1 checkpointer | WorkerCloudflareD1Saver uses env.DB; [worker] extra; v0.1.6 | VERIFIED (README), NOT TESTED | SRC-008 |
| CPU limit | Free: 10 ms CPU/request; network wait not counted; Paid default 30 s | VERIFIED | SRC-004 |
| Startup | Global scope must execute within 1 s; large bundles slow startup | VERIFIED | SRC-004 |
| Worker size | 64 MiB uncompressed (Free and Paid) | VERIFIED | SRC-004 |
| Subrequests | Free: 50 per invocation (incl. D1/R2 calls) | VERIFIED | SRC-004 |

## Critical unresolved issue: CPU budget on Free plan
LangGraph + langchain-core import and graph compilation in Pyodide may exceed 10 ms CPU per request and/or the 1 s startup limit. This is **NOT VERIFIED either way**. Mitigations to test in the spike:
1. Measure cold/warm CPU per request with `wrangler tail` / dashboard metrics.
2. Keep graph nodes thin; run one graph step per request (resumable via checkpoints) so each invocation stays small.
3. Lazy-import LangGraph only on agent routes.
4. If still over limit: (a) Workflows/Queues to split steps (check Free allowances), (b) keep the LangGraph definition but run agent workflows in a local owner-operated Python process for the pilot (documented fallback, no VPS), or (c) owner approves Workers Paid (USD 5/month - paid, requires approval). Decision recorded in ADR-005.

## Compatibility spike exit criteria
See existing `docs/RUNTIME_COMPATIBILITY.md` steps 1-7 plus: CPU p95 per agent step recorded; startup_time_ms recorded; bundle size recorded; D1 subrequest count per step <= 40.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [12_LANGGRAPH/RUNTIME_COMPATIBILITY.md](../12_LANGGRAPH/RUNTIME_COMPATIBILITY.md)
- [13_LANGCHAIN/COMPATIBILITY_MATRIX.md](../13_LANGCHAIN/COMPATIBILITY_MATRIX.md)
- [17_INFRASTRUCTURE_DEPLOYMENT/PYTHON_WORKERS_RUNTIME.md](../17_INFRASTRUCTURE_DEPLOYMENT/PYTHON_WORKERS_RUNTIME.md)

## Related requirements

FR-008

## Open questions

- Does a LangGraph step fit in 10 ms CPU on Workers Free? (spike)
- Will the owner approve Workers Paid if not?
