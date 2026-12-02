# Transaction Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-08-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- D1 executes `batch()` statements atomically (to be confirmed in spike for Python binding); every state change + its audit event + idempotency record go in one batch.
- Optimistic concurrency: `UPDATE ... SET status=?, updated_at=? WHERE id=? AND status=?`; zero rows changed -> 409.
- No cross-database transactions: checkpoint DB writes and core DB writes are separate; design so the core DB is the source of truth (agent_runs.status) and checkpoints are recoverable.
- Money and stock decisions re-read fresh data inside the command, never trusting values cached in agent state.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md](../10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Confirm D1 batch atomicity semantics in Python Workers binding.
