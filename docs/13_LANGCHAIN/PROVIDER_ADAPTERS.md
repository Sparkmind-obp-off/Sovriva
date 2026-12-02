# Provider Adapters (LangChain side)

| Field | Value |
|---|---|
| Document ID | ZOV-13-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | LangChain Integration Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

LangChain integration packages are used only behind our ports (ModelPort, ProviderAdapter). Domain and graph code import our ports, never `langchain_*` directly (NFR-015). Candidates: langchain-cloudflare (Workers AI, Vectorize, Browser Run). Others (Tavily/Firecrawl LangChain integrations) are not used directly; we call provider HTTP APIs via fetch in our adapters to minimise dependencies.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_INTERFACE_CONTRACTS.md](../14_PROVIDER_INTEGRATION/PROVIDER_INTERFACE_CONTRACTS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
