# Workflow Catalog

| Field | Value |
|---|---|
| Document ID | ZOV-11-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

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

### WF-02 Supplier Qualification (summary)
check_completeness -> score_checklist (deterministic) -> summarize_evidence (LLM optional) -> request_approval -> await_decision (interrupt) -> apply_decision.

### WF-04 Catalog Content Drafting
load_verified_facts -> draft_copy (LLM, structured: title<=120, bullets<=5, description<=1500 chars, attributes) -> claim_check (deterministic: every claim must map to a fact; banned terms list) -> return draft (no publication).

### WF-05 Support Reply Drafting
load_ticket_context (order, fulfillment, policy) -> draft_reply (LLM, Bahasa Indonesia, tone rules) -> policy_check (no refund promises without approval) -> return draft.

### WF-06 / WF-07 / WF-08
Deterministic workflows described in 20_OPERATIONS and BUSINESS_RULES.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/GRAPH_DESIGN.md](../12_LANGGRAPH/GRAPH_DESIGN.md)

## Related requirements

FR-008, FR-012, FR-013, FR-014, FR-015, FR-025, FR-026, FR-038, FR-039

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
