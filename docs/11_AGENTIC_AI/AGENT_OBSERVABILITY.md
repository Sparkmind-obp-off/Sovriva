# Agent Observability

| Field | Value |
|---|---|
| Document ID | ZOV-11-017 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | AI Systems Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- agent_runs row per run: status, timestamps, usage_json, error_code, correlation_id.
- Per-node events in logs: node, duration_ms, cpu hint, provider calls, tokens.
- Run detail UI (SCR-O16) shows node timeline from checkpoint history (list checkpoints by thread_id).
- No external tracing service (LangSmith is paid/external) unless owner approves; logs + D1 suffice for MVP.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/LOGGING_AND_OBSERVABILITY.md](../08_BACKEND_ARCHITECTURE/LOGGING_AND_OBSERVABILITY.md)

## Related requirements

FR-018, FR-019

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
