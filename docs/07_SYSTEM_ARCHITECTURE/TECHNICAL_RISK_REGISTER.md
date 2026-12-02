# Technical Risk Register

| Field | Value |
|---|---|
| Document ID | ZOV-07-013 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Risk | L | I | Mitigation | Status |
|---|---|---|---|---|---|
| TR-01 | LangGraph step exceeds 10 ms CPU or 1 s startup on Workers Free | M-H | H | Spike; step-per-request; lazy import; fallback options in ADR-005 | Open |
| TR-02 | A transitive dependency lacks a PyEmscripten wheel | M | H | Spike with exact pins; prefer Cloudflare-maintained packages | Open |
| TR-03 | Clerk Python SDK incompatible with Pyodide | M | M | Implement verifier with Web Crypto (existing doc plan) | Open |
| TR-04 | D1 Free daily limits hard-fail queries (since 2026-09-01) | L-M | H | Query discipline, caching, monitoring | Open |
| TR-05 | Checkpoint growth fills D1 500 MB | M | M | Separate DB; retention; delete_thread after completion + 30 days | Open |
| TR-06 | Interrupt re-execution duplicates side effects | M | H | Side effects after interrupt in separate nodes; idempotency (SRC-009) | Designed |
| TR-07 | Prompt injection via provider content | M | H | Content as data, schema-validated outputs, no tool execution from content | Designed |
| TR-08 | Migration 0001 header still says SOVRIVA | H | L | Fix comment in implementation phase (do not edit applied migrations later) | Open (cosmetic) |
| TR-09 | Single Worker grows beyond size/startup limits | L | M | Split by service binding when measured | Open |
| TR-10 | Webhook spoofing | M | H | Signature verification + idempotency | Designed |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md](../01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md)
- [21_ROADMAP/RISKS_AND_BLOCKERS.md](../21_ROADMAP/RISKS_AND_BLOCKERS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
