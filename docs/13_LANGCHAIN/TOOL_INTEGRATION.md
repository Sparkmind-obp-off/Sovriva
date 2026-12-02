# Tool Integration

| Field | Value |
|---|---|
| Document ID | ZOV-13-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangChain Integration Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Tools are exposed to nodes as plain async functions over ProviderAdapter ports. LangChain `@tool` wrappers are only used if a future node legitimately needs model-driven tool selection - not in MVP (routing is deterministic). Browser automation is never exposed to an LLM tool-selection loop.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [11_AGENTIC_AI/TOOL_REGISTRY.md](../11_AGENTIC_AI/TOOL_REGISTRY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
