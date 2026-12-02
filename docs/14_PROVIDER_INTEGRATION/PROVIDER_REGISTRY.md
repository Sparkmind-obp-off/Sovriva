# Provider Registry

| Field | Value |
|---|---|
| Document ID | ZOV-14-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

No pricing, free quota, rate limit or Indonesia accessibility is assumed from marketing pages. Every 'NOT VERIFIED' must be checked on the official pricing/terms page before activation.

| Provider | Website / API docs | Capabilities | Auth | Pricing / free allowance | Rate limits | Commercial terms | Indonesia access | Cloudflare/Python/LangChain compat | Failure behaviour | Alternative | Classification | Verified on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tavily | https://tavily.com / https://docs.tavily.com | Web search for AI | API key | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | SerpApi / manual | NOT VERIFIED; DISABLED | 2026-12-02 (desk review only) |
| SerpApi | https://serpapi.com | Search engine results JSON | API key | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | Tavily / manual | NOT VERIFIED; DISABLED | 2026-12-02 (desk review only) |
| Firecrawl | https://firecrawl.dev | Crawl/extract to markdown | API key | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | Cloudflare Browser Run (verify) / manual | NOT VERIFIED; DISABLED | 2026-12-02 (desk review only) |
| TinyFish | https://tinyfish.ai (verify) | Browser agent automation | API key | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | Manual | NOT VERIFIED; DISABLED | 2026-12-02 (desk review only) |
| Cloudflare Workers AI | https://developers.cloudflare.com/workers-ai/ | LLM inference via env.AI binding | Binding | Free allocation NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | PARTIALLY VERIFIED: langchain-cloudflare ChatCloudflareWorkersAI example (SRC-003) | Timeout + retry policy; fallback to mock/alternative | Template fallback | PARTIALLY VERIFIED (binding usable from Python per SRC-003); DISABLED | 2026-12-02 (desk review only) |
| Midtrans | https://midtrans.com/id/biaya / https://docs.midtrans.com | Payments: VA, QRIS, e-wallet, cards | Server key (Basic) | Per-transaction: VA Rp4.000, QRIS 0.7%, e-wallet 1.5-2%, cards 2.9%+Rp2.000 (SRC-012) | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | Xendit, DOKU | PAID (per transaction); DISABLED | 2026-12-02 (desk review only) |
| Xendit | https://www.xendit.co/id/ | Payments | API key | NOT VERIFIED (only secondary sources) | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | Midtrans | NOT VERIFIED; DISABLED | 2026-12-02 (desk review only) |
| Clerk | https://clerk.com | Identity | Publishable + secret key, JWT key | Free tier NOT VERIFIED in this phase | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED | NOT VERIFIED (plain HTTPS via fetch expected to work) | Timeout + retry policy; fallback to mock/alternative | Other OIDC | Selected; NOT VERIFIED pricing | 2026-12-02 (desk review only) |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-012 | [Midtrans - Biaya](https://midtrans.com/id/biaya) | VERIFIED |
| SRC-013 | [Xendit pricing (secondary sources only)](https://www.xendit.co/id/biaya/) | NOT VERIFIED |
| SRC-017 | [Clerk Docs - Manual JWT verification](https://clerk.com/docs/guides/sessions/manual-jwt-verification) | NOT VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/PROVIDER_COMPATIBILITY_MATRIX.md](PROVIDER_COMPATIBILITY_MATRIX.md)
- [14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md](PROVIDER_COST_POLICY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
