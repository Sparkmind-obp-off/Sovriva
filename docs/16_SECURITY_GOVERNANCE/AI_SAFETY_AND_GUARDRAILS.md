# AI Safety and Guardrails

| Field | Value |
|---|---|
| Document ID | ZOV-16-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Security Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Risk | Guardrail |
|---|---|
| Prompt injection | Untrusted content delimited and labelled; never alters routing/tools; heuristics flag suspicious content |
| Hallucinated facts | Claims must map to evidence (WF-04 claim_check); numbers only from deterministic nodes |
| Unauthorized actions | Agents have no write tools for prices/orders/payments/messages; approvals required |
| Deceptive customer interaction | No AI impersonating humans in live channels; drafts human-sent |
| Bias/unfair content | Brand voice rules; review of drafts |
| Data leakage | No PII/secrets in prompts; provider data retention terms reviewed before activation |
| Cost abuse | Budgets, kill switch |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENTIC_PRINCIPLES.md](../11_AGENTIC_AI/AGENTIC_PRINCIPLES.md)
- [12_LANGGRAPH/LANGGRAPH_SECURITY.md](../12_LANGGRAPH/LANGGRAPH_SECURITY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
