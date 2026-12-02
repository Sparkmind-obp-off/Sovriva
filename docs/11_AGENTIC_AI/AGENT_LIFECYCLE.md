# Agent Run Lifecycle

| Field | Value |
|---|---|
| Document ID | ZOV-11-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
stateDiagram-v2
  [*] --> queued
  queued --> running: step executed
  running --> running: next step (per request)
  running --> waiting_approval: interrupt()
  waiting_approval --> running: Command(resume) via approval decision
  running --> completed
  running --> failed: unrecoverable error
  running --> halted_budget: budget exhausted
  queued --> cancelled
  running --> cancelled
  waiting_approval --> cancelled
```
Execution model (proposal): **step-per-request** - each API call (`POST /agent-runs/{id}/advance`, triggered by UI polling or cron) executes until the next checkpoint boundary within a CPU budget, keeping each Worker invocation small (RUNTIME_COMPATIBILITY TR-01). The authoritative status lives in `agent_runs.status`.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [12_LANGGRAPH/INTERRUPT_AND_RESUME.md](../12_LANGGRAPH/INTERRUPT_AND_RESUME.md)
- [07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md](../07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md)

## Related requirements

FR-018, FR-019

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
