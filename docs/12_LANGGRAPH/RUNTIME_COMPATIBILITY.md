# LangGraph Runtime Compatibility

| Field | Value |
|---|---|
| Document ID | ZOV-12-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Principal Python Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Item | Status | Evidence |
|---|---|---|
| StateGraph async execution in Python Workers | PARTIALLY VERIFIED (vendor README example), NOT TESTED by ZOVRENA | SRC-008 |
| Sync graph.invoke in Workers | VERIFIED NOT SUPPORTED | SRC-008 |
| WorkerCloudflareD1Saver | PARTIALLY VERIFIED (README, v0.1.6) | SRC-008 |
| Exact LangGraph version compatible with Pyodide packaging | NOT VERIFIED | Existing docs/RUNTIME_COMPATIBILITY.md notes upstream stubs/workarounds |
| CPU per step within 10 ms (Free) | NOT VERIFIED - key risk | SRC-004 |
| interrupt() + Command resume with D1 saver | NOT VERIFIED | Spike step |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md](../07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
