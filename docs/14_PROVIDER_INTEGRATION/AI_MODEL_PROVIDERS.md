# AI Model Providers

| Field | Value |
|---|---|
| Document ID | ZOV-14-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Option | Integration | Cost | Status | Notes |
|---|---|---|---|---|
| Template/fixture (default) | Deterministic | Rp0 | Active in design | Always available fallback |
| Cloudflare Workers AI | env.AI binding; langchain-cloudflare | Free allocation NOT VERIFIED | PARTIALLY VERIFIED compat; DISABLED | No external API key; data stays on Cloudflare |
| OpenAI / Anthropic / Google | HTTPS API | PAID | NOT VERIFIED; DISABLED | Owner approval + DPA review needed |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [13_LANGCHAIN/MODEL_INTEGRATION.md](../13_LANGCHAIN/MODEL_INTEGRATION.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
