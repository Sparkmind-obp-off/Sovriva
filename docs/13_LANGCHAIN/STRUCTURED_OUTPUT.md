# Structured Output

| Field | Value |
|---|---|
| Document ID | ZOV-13-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangChain Integration Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Every LLM call declares an output schema (JSON schema / TypedDict / Pydantic if available).
- Parse -> validate -> on failure one repair attempt -> deterministic fallback.
- Schemas: ResearchPlan(steps<=6), EvidenceSummary, ProductNarrative(max 800 chars), ListingDraft, SupportReplyDraft.
- Numeric fields from LLMs are ignored for decisions; numbers come from deterministic nodes.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/STATE_SCHEMA.md](../12_LANGGRAPH/STATE_SCHEMA.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
