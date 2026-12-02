# Agentic System Overview

| Field | Value |
|---|---|
| Document ID | ZOV-11-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | AI Systems Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Position
Agents are **bounded capabilities inside workflows**, not autonomous business owners. LangGraph is the only orchestrator (ADR-005); LangChain only supplies model/tool adapters where justified (ADR-006).

## Workflow catalogue
| ID | Name | Engine | Purpose | Requirements |
|---|---|---|---|---|
| WF-01 | Product Research and Readiness | LangGraph (primary) | Research request -> validated recommendation -> human approval -> readiness | FR-008, FR-009, FR-010, FR-016, FR-040 |
| WF-02 | Supplier Qualification | LangGraph subgraph | Checklist completeness, evidence summary, score, human decision | FR-012 |
| WF-03 | Margin Analysis | Deterministic function (called as a LangGraph node) | Exact landed cost and contribution margin; no LLM | FR-014 |
| WF-04 | Catalog Content Drafting | LangGraph | Draft Bahasa Indonesia listing copy from verified facts; flag unverified claims | FR-039 |
| WF-05 | Support Reply Drafting | LangGraph | Draft reply from ticket + order + policy; human sends | FR-036, FR-038 |
| WF-06 | Offer Freshness Monitor | Deterministic job (no LLM) | Flag stale offers/prices; create tasks | FR-013 |
| WF-07 | Price Change Approval | Deterministic workflow + approval | Proposed price -> margin check -> approval -> apply | FR-015 |
| WF-08 | Order Exception Triage | Deterministic rules + optional LLM summary | Late/lost/damaged detection and operator task creation | FR-025, FR-026 |

```mermaid
flowchart LR
  UI[Ops UI] -->|start / poll / decide| API[Worker API]
  API --> G[LangGraph graph - async]
  G --> N1[Deterministic nodes]
  G --> N2[LLM-assisted nodes - optional]
  N2 --> LC[LangChain model adapter]
  G --> P[Provider ports - mock default]
  G --> CK[(Checkpoints D1)]
  G -->|interrupt| AP[Approval service]
  AP -->|Command resume| G
```
Current status: only the deterministic mock function `run_mock_product_research` exists (VERIFIED); no LangGraph code exists.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [11_AGENTIC_AI/WORKFLOW_CATALOG.md](WORKFLOW_CATALOG.md)
- [12_LANGGRAPH/LANGGRAPH_OVERVIEW.md](../12_LANGGRAPH/LANGGRAPH_OVERVIEW.md)
- [22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md](../22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
