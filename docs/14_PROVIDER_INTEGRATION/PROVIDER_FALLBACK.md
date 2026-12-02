# Provider Fallback

| Field | Value |
|---|---|
| Document ID | ZOV-14-016 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Capability | Primary (if enabled) | Fallback 1 | Fallback 2 |
|---|---|---|---|
| web_search | Tavily | SerpApi | Manual evidence / mock |
| web_extraction | Firecrawl | Plain fetch of public page (if allowed) | Manual |
| llm | Workers AI | Template | Skip narrative |
| payments | Midtrans | Marketplace checkout only | - |
| notifications | Email provider | Manual WhatsApp by operator | - |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md](PROVIDER_REGISTRY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
