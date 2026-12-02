# Agent State Management

| Field | Value |
|---|---|
| Document ID | ZOV-11-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Graph state is a typed schema (12_LANGGRAPH/STATE_SCHEMA.md). Rules: state holds references and small values, not large documents (evidence excerpts <= 2 KB each, full content optional in R2); money in integer minor units; no secrets or raw tokens in state; PII never enters research state. Authoritative business data stays in D1 transactional tables; graph state is a working copy that must be re-validated before side effects.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/STATE_SCHEMA.md](../12_LANGGRAPH/STATE_SCHEMA.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
