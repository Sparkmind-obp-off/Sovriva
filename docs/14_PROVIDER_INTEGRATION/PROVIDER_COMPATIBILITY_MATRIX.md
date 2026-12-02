# Provider Compatibility Matrix

| Field | Value |
|---|---|
| Document ID | ZOV-14-017 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Provider | Cloudflare Workers (fetch) | Python Workers | LangChain integration | Classification |
|---|---|---|---|---|
| Tavily | Expected (HTTPS) | NOT VERIFIED | Exists upstream (not used) | NOT VERIFIED / DISABLED |
| SerpApi | Expected | NOT VERIFIED | Exists upstream (not used) | NOT VERIFIED / DISABLED |
| Firecrawl | Expected | NOT VERIFIED | Exists upstream (not used) | NOT VERIFIED / DISABLED |
| TinyFish | Expected | NOT VERIFIED | Unknown | NOT VERIFIED / DISABLED |
| Workers AI | Native binding | PARTIALLY VERIFIED (SRC-003) | langchain-cloudflare (SRC-007) | PARTIALLY VERIFIED / DISABLED |
| Midtrans | Expected | NOT VERIFIED | n/a | PAID / DISABLED |
| Clerk | JWT verify via Web Crypto expected | NOT VERIFIED | n/a | NOT VERIFIED |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-007 | [GitHub - cloudflare/langchain-cloudflare](https://github.com/cloudflare/langchain-cloudflare) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [13_LANGCHAIN/COMPATIBILITY_MATRIX.md](../13_LANGCHAIN/COMPATIBILITY_MATRIX.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
