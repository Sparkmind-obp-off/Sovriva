# Human in the Loop

| Field | Value |
|---|---|
| Document ID | ZOV-11-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Workflow | Gate | Approver | Mechanism | Timeout behaviour |
|---|---|---|---|---|
| WF-01 | Product recommendation | owner/admin | interrupt() in await_decision + approval_requests row | Stays waiting; overdue after 48 h (FR-020); auto-cancel after 14 days (proposal) |
| WF-02 | Supplier qualification | owner/admin | interrupt() | Same |
| WF-04 | Content publication | owner/admin | Outside graph: publication request (FR-017) | - |
| WF-05 | Sending reply | operator | Outside graph: send button | - |
| WF-07 | Price change | owner | Approval service | Expires after 7 days |
| Provider activation | - | owner | Approval service | - |

On resume after long pauses, nodes re-read prices/offers/permissions before effects (SRC-009).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md](../12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md)
- [16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md](../16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md)

## Related requirements

FR-016, FR-020

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
