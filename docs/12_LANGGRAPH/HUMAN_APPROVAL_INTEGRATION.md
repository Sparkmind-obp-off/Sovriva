# Human Approval Integration

| Field | Value |
|---|---|
| Document ID | ZOV-12-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
sequenceDiagram
  participant G as WF-01 graph
  participant AS as Approval service
  participant DB as D1
  participant O as Owner (SCR-O17)
  G->>AS: request_approval(run_id) [idempotent by run_id]
  AS->>DB: INSERT approval_requests (pending) + audit
  G->>G: await_decision -> interrupt() -> checkpoint, status waiting_approval
  O->>AS: POST decision (approve, note)
  AS->>DB: UPDATE ... WHERE status='pending' (1 row) + audit
  AS->>G: ainvoke(Command(resume=decision), thread_id)
  G->>G: apply_decision re-reads product/offer state, applies idempotently
```
The approval record in D1 is the decision of record; the resume value is the transport (SRC-009 'approval lives outside the graph' pattern).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md](../16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md)

## Related requirements

FR-016, FR-020

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
