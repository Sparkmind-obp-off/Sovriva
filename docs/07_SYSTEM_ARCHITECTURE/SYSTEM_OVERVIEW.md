# System Overview

| Field | Value |
|---|---|
| Document ID | ZOV-07-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Summary
ZOVRENA is a **modular monolith** deployed as a Cloudflare **Python Worker** (`zovrena-api`, existing) exposing versioned JSON APIs for the storefront and the ops console, backed by **D1** (relational), **R2** (media/artifacts), with **LangGraph** running agent workflows inside the same Worker (async only) and checkpointing to D1. Frontends are static assets served from Cloudflare (approach evaluated in 09_FRONTEND_ARCHITECTURE).

## C4 - Context
```mermaid
flowchart TB
  cust([Customer]) -->|HTTPS| zov[ZOVRENA system]
  ops([Owner / Operators]) -->|HTTPS| zov
  zov -->|verify sessions| clerk[Clerk - identity]
  zov -->|optional, disabled by default| prov[Research providers: Tavily, SerpApi, Firecrawl, TinyFish]
  zov -->|optional, disabled| llm[LLM providers: Workers AI / others]
  zov -->|Pilot, approval required| pay[Payment gateway e.g. Midtrans]
  ops -->|manual| sup([Suppliers])
  ops -->|manual| mkt([Marketplaces])
  sup --> courier([Couriers]) --> cust
```

## C4 - Containers
```mermaid
flowchart LR
  subgraph CF[Cloudflare account - owner]
    store[Storefront static assets]
    opsui[Ops console static assets]
    api[zovrena-api Python Worker<br/>modular monolith + LangGraph]
    d1[(D1 zovrena-core)]
    d1c[(D1 zovrena-agent-state<br/>LangGraph checkpoints)]
    r2[(R2 zovrena-media)]
  end
  store -->|fetch /api/v1/storefront| api
  opsui -->|fetch /api/v1 + Bearer| api
  api --> d1
  api --> d1c
  api --> r2
  api --> clerk[Clerk JWKS/public key]
  api -.disabled.-> ext[External providers]
```
Separate D1 database for checkpoints is a proposal (keeps opaque checkpoint blobs out of the transactional DB, isolates growth against the 500 MB Free per-DB limit SRC-005).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-001 | [Cloudflare Docs - Python Workers](https://developers.cloudflare.com/workers/languages/python/) | VERIFIED |
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/SYSTEM_COMPONENTS.md](SYSTEM_COMPONENTS.md)
- [07_SYSTEM_ARCHITECTURE/TECH_STACK.md](TECH_STACK.md)
- [22_DECISION_RECORDS/ADR-010-modular-monolith.md](../22_DECISION_RECORDS/ADR-010-modular-monolith.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
