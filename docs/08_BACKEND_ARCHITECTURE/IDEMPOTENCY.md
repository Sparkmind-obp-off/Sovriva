# Idempotency

| Field | Value |
|---|---|
| Document ID | ZOV-08-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Header `Idempotency-Key` (UUID v4, client-generated) required on POST that create resources or trigger side effects (orders, research requests, approvals decisions, price changes, provider activation).
- Table `idempotency_keys(workspace_id, key, route, request_hash, response_status, response_body, created_at)`, PK (workspace_id, key); TTL 24 h (cleanup on access).
- Same key + same request hash -> replay stored response. Same key + different hash -> 422 `idempotency.key_reuse`.
- LangGraph: thread_id = research run id; node side effects keyed by (run_id, node, attempt-independent key).
- Webhooks: dedupe by provider event id.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md)

## Related requirements

FR-008, FR-032, FR-033

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
