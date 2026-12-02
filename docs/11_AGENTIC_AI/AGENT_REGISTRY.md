# Agent (Workflow) Registry

| Field | Value |
|---|---|
| Document ID | ZOV-11-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Name | Owner role | Trigger | Tools/ports | LLM | Budget default | Status |
|---|---|---|---|---|---|---|---|
| WF-01 | Product Research and Readiness | operator | POST research/requests | web_search, web_extraction (mock) | Optional | 20 provider calls, 20k tokens, Rp0 est. | Designed |
| WF-02 | Supplier Qualification | operator | POST qualifications | none (internal data) / web_extraction optional | Optional summary | 5 calls, 5k tokens | Designed |
| WF-03 | Margin Analysis | - | function call | none | No | - | Implemented (margin.py) |
| WF-04 | Catalog Content Drafting | operator | POST content-drafts | none | Yes | 10k tokens | Designed |
| WF-05 | Support Reply Drafting | operator | POST draft-replies | none | Yes | 5k tokens | Designed |
| WF-06 | Offer Freshness Monitor | system | cron daily / lazy | none | No | - | Designed |
| WF-07 | Price Change Approval | operator | POST price-changes | none | No | - | Designed |
| WF-08 | Order Exception Triage | system | cron / on update | none | Optional summary | 2k tokens | Designed |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/TOOL_REGISTRY.md](TOOL_REGISTRY.md)
- [11_AGENTIC_AI/AGENT_COST_GOVERNANCE.md](AGENT_COST_GOVERNANCE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
