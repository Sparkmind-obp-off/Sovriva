# Error and Retry Policy

| Field | Value |
|---|---|
| Document ID | ZOV-12-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Node type | Retry | Backoff | Timeout | On final failure |
|---|---|---|---|---|
| Provider call | max_retries from ProviderPolicy (0-3, existing validation) | Exponential 1s,2s,4s + jitter | timeout_seconds (1-60, existing) | Continue with partial evidence |
| LLM call | 1 repair retry | - | 30 s | Deterministic fallback |
| DB service call | 2 on transient errors | 200 ms, 600 ms | - | Fail run (resumable) |
| Deterministic node | 0 | - | - | Fail run |

LangGraph RetryPolicy may be used per node if available in the pinned version; otherwise retries live in adapters.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/AGENT_FAILURE_HANDLING.md](../11_AGENTIC_AI/AGENT_FAILURE_HANDLING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
