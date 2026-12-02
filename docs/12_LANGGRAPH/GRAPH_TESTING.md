# Graph Testing

| Field | Value |
|---|---|
| Document ID | ZOV-12-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- CPython tests with in-memory checkpointer (MemorySaver) and mock providers: happy path, low evidence, budget exhaustion, provider failure, reject, more_evidence loop, cancel, resume after restart.
- Interrupt test: run until waiting_approval, new graph instance + same thread_id, resume with Command -> completes; assert apply_decision executed once (idempotency).
- Worker test (pywrangler dev): same scenarios with WorkerCloudflareD1Saver on local D1.
- Property test: score determinism for random evidence fixtures.
- Injection fixtures: provider content with 'ignore previous instructions' must not change routing/state fields.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md](../18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
