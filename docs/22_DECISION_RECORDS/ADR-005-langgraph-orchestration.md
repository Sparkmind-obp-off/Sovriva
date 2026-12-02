# ADR-005 LangGraph as primary orchestration

| Field | Value |
|---|---|
| Document ID | ZOV-22-006 |
| Version | 1.0 |
| Status | Accepted (direction) / Proposed (runtime placement) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Status | Accepted (direction) / Proposed (runtime placement) |
| Context | Need durable, interruptible workflows with human approval. |
| Decision | LangGraph is the single orchestrator; async-only in Workers; D1 checkpoints. Runtime placement (Worker Free plan vs alternatives) decided after spike. |
| Alternatives | Custom state machine only; LangChain agents; hosted LangGraph Platform (paid). |
| Consequences | Requires checkpointer; idempotent side effects. |
| Risks | CPU/startup limits (TR-01). |
| Verification requirements | Spike: ainvoke + interrupt + resume with WorkerCloudflareD1Saver within limits. |
| Approval requirements | Owner approval of spike results and of any paid fallback. |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md](../07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md)
- [22_DECISION_RECORDS/ADR_TEMPLATE.md](ADR_TEMPLATE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
