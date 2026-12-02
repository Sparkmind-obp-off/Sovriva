# Tool Registry

| Field | Value |
|---|---|
| Document ID | ZOV-11-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Agentic Workflow Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Tool | Capability | Port | Default adapter | Live adapters (disabled) | Side effects | Approval to enable |
|---|---|---|---|---|---|---|
| web_search | Search results | ProviderAdapter(WEB_SEARCH) | Mock fixtures | Tavily, SerpApi | None (read) | Owner |
| web_extraction | Extract public page content | ProviderAdapter(WEB_EXTRACTION) | Mock fixtures | Firecrawl | None (read) | Owner |
| browser_automation | User-authorized browser tasks | ProviderAdapter(BROWSER_AUTOMATION) | Disabled | TinyFish | Potentially (must stop before irreversible) | Owner + per-action approval |
| llm_structured | Structured text generation | ModelPort | Template/fixture | Workers AI via langchain-cloudflare (candidate) | None | Owner |
| catalog_read / supplier_read / order_read | Internal data | Service interfaces | D1 | - | None | - |
| approval_create | Create approval request | ApprovalService | D1 | - | DB write (idempotent) | - |

Capabilities enum exists in code: web_search, web_extraction, browser_automation (VERIFIED). Tools never receive secrets in arguments; adapters read secrets from env bindings.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md](../14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
