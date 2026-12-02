# ADR-006 LangChain as supporting integration layer

| Field | Value |
|---|---|
| Document ID | ZOV-22-007 |
| Version | 1.0 |
| Status | Accepted (direction) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Accepted (direction) |
| Context | Avoid two orchestration runtimes. |
| Decision | LangChain used only inside LangGraph nodes for model/tool adapters and structured output. |
| Alternatives | No LangChain at all (possible; keep optional); LangChain agents (rejected). |
| Consequences | Smaller dependency surface if used sparingly. |
| Risks | Version drift with LangGraph. |
| Verification requirements | Import-lint: no AgentExecutor usage. |
| Approval requirements | Owner. |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md)
- [22_DECISION_RECORDS/ADR_TEMPLATE.md](ADR_TEMPLATE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
