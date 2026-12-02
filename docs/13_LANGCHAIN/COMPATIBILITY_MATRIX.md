# LangChain/LangGraph Compatibility Matrix

| Field | Value |
|---|---|
| Document ID | ZOV-13-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Principal Python Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Package | Purpose | Pyodide/Workers status | Evidence | Pin |
|---|---|---|---|---|
| langgraph | Orchestration | PARTIALLY VERIFIED (vendor example) | SRC-003, SRC-008 | TBD in spike |
| langchain-core | Prompts, messages, parsers | PARTIALLY VERIFIED (vendor statement) | SRC-003 | TBD |
| langchain-cloudflare | Workers AI chat/embeddings | PARTIALLY VERIFIED (vendor example) | SRC-003, SRC-007 | TBD |
| langgraph-checkpoint-cloudflare-d1[worker] | D1 checkpoints | PARTIALLY VERIFIED (README) | SRC-008 | >= 0.1.6 |
| pydantic / pydantic-core | Schemas | NOT VERIFIED | - | TBD |
| httpx / requests | HTTP in adapters | Vendor says fetch-backed support upstreamed | SRC-003 | Prefer workers fetch |
| Clerk backend SDK | Auth | NOT VERIFIED | existing docs | Avoid unless spike passes |

No package is 'approved' until the spike records exact versions, bundle size, startup time and CPU.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md](../07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md)
- [12_LANGGRAPH/RUNTIME_COMPATIBILITY.md](../12_LANGGRAPH/RUNTIME_COMPATIBILITY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
