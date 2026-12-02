# Business Assumptions

| Field | Value |
|---|---|
| Document ID | ZOV-01-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Assumption | Type | How to validate | Status |
|---|---|---|---|---|
| BA-01 | Indonesian consumers buy everyday physical goods online at scale | Confirmed fact (macro) | SRC-010 e-commerce GMV US$65B 2024 (estimate by report authors) | Supported |
| BA-02 | Local suppliers will fulfil under ZOVRENA orders with neutral packaging | Hypothesis | Contact 5+ suppliers (requires owner approval to contact) | Unvalidated |
| BA-03 | A curated, trust-led positioning can win against marketplace sellers | Hypothesis | Conversion and repeat rate in pilot vs marketplace baseline | Unvalidated |
| BA-04 | 20%+ contribution margin achievable after fees and returns | Hypothesis | Margin analyses on real offers (WF-03) | Unvalidated |
| BA-05 | Cloudflare free tier is sufficient for pilot traffic | Estimate | Limits SRC-004/005/006 vs expected traffic (<100k req/day) | Plausible |
| BA-06 | Bounded agents reduce research time | Hypothesis | Measure manual baseline vs WF-01 | Unvalidated |
| BA-07 | Owner has or will establish a legal entity able to sell and accept payments | Assumption | Owner confirmation; payment gateway KYC | Unknown |

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-005 | [Cloudflare Docs - D1 limits and pricing (+ changelog 2026-09-01)](https://developers.cloudflare.com/d1/platform/limits/) | PARTIALLY VERIFIED |
| SRC-006 | [Cloudflare Docs - R2 pricing](https://developers.cloudflare.com/r2/pricing/) | VERIFIED |
| SRC-010 | [Google Indonesia Blog - e-Conomy SEA 2024](https://blog.google/intl/id-id/e-conomy-sea-2024-perekonomian-digital-indonesia-akan-mencapai-gmv-90-miliar-pada-tahun-2024/) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md](../00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
