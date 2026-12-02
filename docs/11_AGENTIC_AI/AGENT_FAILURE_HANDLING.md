# Agent Failure Handling

| Field | Value |
|---|---|
| Document ID | ZOV-11-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Failure | Detection | Response | Run status |
|---|---|---|---|
| Invalid input | validate_input | Return errors | failed |
| Provider timeout/5xx | Adapter | Retry with backoff (max per policy), then continue with partial evidence | running |
| Provider disabled | Registry | Use mock (dev) or skip capability with note | running |
| LLM invalid structured output | Schema validation | Retry once with repair prompt, else deterministic fallback | running |
| Budget exhausted | Budget guard | Stop calls | halted_budget |
| CPU/time limit hit | Worker error / step timeout | Resume from last checkpoint on next advance | running |
| Unexpected exception | Graph runtime | Record error, keep checkpoint | failed (resumable by admin) |
| State conflict on apply | Optimistic concurrency | Do not apply; create review task | completed (needs_review) |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/ERROR_AND_RETRY_POLICY.md](../12_LANGGRAPH/ERROR_AND_RETRY_POLICY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
