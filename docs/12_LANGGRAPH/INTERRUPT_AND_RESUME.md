# Interrupt and Resume

| Field | Value |
|---|---|
| Document ID | ZOV-12-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```python
async def await_decision(state: ResearchState) -> dict:
    # NO side effects before interrupt() - node re-runs from the top on resume (SRC-009)
    decision = interrupt(
        {"approval_id": state["approval_id"], "summary": state["recommendation"]},
        # typed response_schema per SRC-009 (if supported in pinned version)
    )
    return {"decision": decision}
```
Resume path: `POST /api/v1/approvals/{id}/decision` -> approval service validates permission and pending status (conditional UPDATE) -> `await graph.ainvoke(Command(resume=decision), config)` with the same thread_id. Rules: never wrap interrupt in try/except; one interrupt per node; decision validated server-side before resume; cancelled runs refuse resume.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md](HUMAN_APPROVAL_INTEGRATION.md)
- [15_API_CONTRACTS/APPROVAL_API.md](../15_API_CONTRACTS/APPROVAL_API.md)

## Related requirements

FR-016, FR-019

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
