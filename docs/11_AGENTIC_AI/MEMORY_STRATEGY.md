# Memory Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-11-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | AI Systems Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Memory type | MVP decision | Rationale |
|---|---|---|
| Short-term (within run) | Graph state + checkpoints | Required for resume |
| Long-term semantic (vector) | Not in MVP | No proven need; adds cost (Vectorize) and complexity |
| Organizational knowledge (policies, rubric) | Versioned config/code, injected into prompts | Deterministic and reviewable |
| Past research reuse | SQL lookup of prior research by keyword/category | Cheap, explainable |

langmem-cloudflare-vectorize exists (SRC-007) and may be reconsidered with evidence.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [12_LANGGRAPH/CHECKPOINTING.md](../12_LANGGRAPH/CHECKPOINTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
