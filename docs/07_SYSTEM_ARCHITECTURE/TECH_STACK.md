# Technology Stack

| Field | Value |
|---|---|
| Document ID | ZOV-07-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Layer | Choice | Status | Evidence / note |
|---|---|---|---|
| Runtime | Cloudflare Python Workers (Pyodide), Python >= 3.13 per pyproject | Selected; GA per Cloudflare (Sep 2026) | SRC-001, SRC-003 |
| Tooling | uv + pywrangler (workers-py) + wrangler | Selected; pywrangler declared in dev deps | SRC-002 |
| HTTP layer | Native WorkerEntrypoint router (existing) - optionally FastAPI via workers.asgi later | Existing minimal router | SRC-003 ASGI connector exists; FastAPI adds bundle/startup cost - evaluate in spike |
| Database | Cloudflare D1 (SQLite) | Selected; migration 0001 authored, not applied | SRC-005 |
| Object storage | Cloudflare R2 | Proposed | SRC-006 |
| Agent orchestration | LangGraph (StateGraph, async) | Selected; pending spike | SRC-008, SRC-009 |
| Checkpointing | langgraph-checkpoint-cloudflare-d1[worker] WorkerCloudflareD1Saver | Candidate | SRC-008 (v0.1.6 adds Worker saver) |
| Model/tool integration | langchain-core (+ langchain-cloudflare for Workers AI) | Candidate, only where justified | SRC-003, SRC-007 |
| Identity | Clerk | Selected (existing doc) | SRC-017 (not re-verified) |
| Frontend | See FRONTEND_STACK.md (recommendation: server-rendered HTML from the Python Worker + small progressive JS for store; static SPA-lite for ops) | Proposal | - |
| Tests | pytest/unittest on CPython + pywrangler dev smoke tests | Existing: 15 tests pass on CPython 3.12 locally | Verified in this audit |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-001 | [Cloudflare Docs - Python Workers](https://developers.cloudflare.com/workers/languages/python/) | VERIFIED |
| SRC-002 | [Cloudflare Docs - Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) | VERIFIED |
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |
| SRC-017 | [Clerk Docs - Manual JWT verification](https://clerk.com/docs/guides/sessions/manual-jwt-verification) | NOT VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md](RUNTIME_COMPATIBILITY.md)
- [09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md](../09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
