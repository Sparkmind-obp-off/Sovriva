# Agent Roles and Responsibilities

| Field | Value |
|---|---|
| Document ID | ZOV-11-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Capabilities from the brief mapped to concrete workflow nodes. These are **not** separate autonomous agents.

| Capability | Implemented as | Method | Output authority | Human gate |
|---|---|---|---|---|
| Product Research | WF-01 nodes plan_research, collect_evidence | LLM-assisted planning (optional) + provider calls | Draft only | Operator |
| Demand Analysis | WF-01 validate_evidence + score (demand criterion) | Deterministic | Score input | - |
| Product Evaluation | WF-01 evaluate_product | Deterministic rubric + optional LLM narrative | Recommendation | Owner/admin approves |
| Supplier Evaluation | WF-02 | Deterministic checklist score + LLM summary | Recommendation | Owner/admin decides |
| Margin Analysis | WF-03 (function) | Deterministic only | Numbers | - |
| Catalog Assistance | WF-04 | LLM draft + claim check | Draft | Operator edits, owner publishes |
| Commerce Operations Assistance | WF-06, WF-08 | Deterministic rules (+ optional LLM summary) | Alerts/tasks | Operator acts |
| Customer Support Assistance | WF-05 | LLM draft from order + policy | Draft | Operator sends |
| Analytics Assistance | Not in MVP | - | - | - |

### Deterministic vs LLM decision rule
Use an LLM only if (a) the task is linguistic, (b) a deterministic template is insufficient, (c) output can be schema-validated, and (d) an error is caught by a human before external effect. Otherwise use code.

Existing docs/ARCHITECTURE.md lists 7 'bounded agents'; this table maps them: Market Research + Product Research -> WF-01; Supplier Evaluation -> WF-02; Listing Assistant -> WF-04; Margin Analyst -> WF-03 (deterministic); Support Drafting -> WF-05; Operations Monitor -> WF-06/WF-08.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENT_REGISTRY.md](AGENT_REGISTRY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
