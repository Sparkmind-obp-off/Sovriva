# Subgraph Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-12-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangGraph Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

WF-02 (supplier qualification) is compiled as a subgraph reusable standalone and inside WF-01 (lite mode without its own interrupt). Subgraph interrupts restart the parent node from the beginning on resume (SRC-009), so the WF-01 node calling WF-02 contains no side effects before the call. Namespaces: checkpoint_ns per subgraph.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [11_AGENTIC_AI/AGENT_COORDINATION.md](../11_AGENTIC_AI/AGENT_COORDINATION.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
