# Business Model and Model Comparison

| Field | Value |
|---|---|
| Document ID | ZOV-01-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Business model canvas (summary)
| Block | Content |
|---|---|
| Customer segments | Indonesian online shoppers (hypothesis segments in 04_CUSTOMER_EXPERIENCE/CUSTOMER_SEGMENTATION.md) |
| Value proposition | Curated, verified products; transparent total price; accountable after-sales |
| Channels | Marketplace shops (proposed), owned storefront zovrena.biz.id, social content |
| Customer relationships | Self-service + human support; post-purchase follow-up |
| Revenue streams | Product margin (see REVENUE_MODEL.md) |
| Key resources | Supplier relationships, evidence/research records, brand trust, ops software |
| Key activities | Product research, supplier qualification, listing, order ops, support |
| Key partners | Suppliers, couriers, payment gateway, marketplaces |
| Cost structure | COGS, shipping subsidy, platform/payment fees, returns, ads (if approved), tooling (Rp0-first) |

## Fulfillment & distribution model comparison
Estimates are **qualitative hypotheses**, not measured data. Margin ranges are illustrative assumptions to be replaced by margin analyses (WF-03).

| Model | Capital | Ops complexity | Margin potential | Supplier dependency | Shipping & returns | Quality control | Customer experience | Scalability | Indonesia suitability |
|---|---|---|---|---|---|---|---|---|---|
| Supplier-fulfilled (local supplier ships under ZOVRENA order) | Very low | Medium | Low-Medium (10-25% est.) | High | Supplier-controlled; returns negotiated | Low (no inspection) | Medium | High | Good: dense local supplier base in Java; COD/e-wallet norms |
| Dropshipping (marketplace/agent supplier, incl. cross-border) | Very low | Medium | Low (5-20% est.) | Very high | Long lead times for cross-border; returns hard | Very low | Low-Medium | High | Weak for cross-border: Permendag 31/2023 restrictions (SRC-014, partially verified); local dropship OK |
| Inventory-based (buy and hold stock) | High | High | High (25-50% est.) | Low | Full control; storage + packing needed | High | High | Medium (capital-bound) | Good but conflicts with Rp0-first |
| Hybrid (supplier-fulfilled first, small buffer stock for proven SKUs) | Low then Medium | Medium-High | Medium-High | Medium | Mixed | Medium (proven SKUs inspected) | Medium-High | High | Good; capital only after evidence |
| Marketplace-first distribution (Shopee/Tokopedia-TikTok/Lazada) | Low | Medium | Reduced by commission/fees | Platform dependency | Platform logistics/returns rules | - | Platform-standard | High traffic | Very strong: where Indonesian demand already is (SRC-010) |
| Owned storefront (zovrena.biz.id) | Low (Rp0 infra on Cloudflare free) | Medium | Higher (no commission) | None | Own policy | - | Brand-controlled | Limited by traffic acquisition | Weak alone: no traffic; strong for trust/repeat |

## Recommendation (proposal, requires owner approval - ADR-002)
**Start: local supplier-fulfilled commerce, marketplace-first distribution, with the owned storefront as trust/repeat channel; evolve to hybrid only for SKUs with proven demand.**

Trade-offs accepted:
- Lower margin and supplier dependency in exchange for Rp0 capital and fast learning.
- Weak quality control mitigated by mandatory sample purchase before publication (requires owner approval of the sample spend - this is a paid action).
- Marketplace fees reduce margin; accepted because traffic acquisition on an owned store is unproven and paid ads are prohibited without approval.

Rejected for start: cross-border dropship (regulatory risk SRC-014, long delivery, returns), inventory-first (violates Rp0-first).

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-010 | [Google Indonesia Blog - e-Conomy SEA 2024](https://blog.google/intl/id-id/e-conomy-sea-2024-perekonomian-digital-indonesia-akan-mencapai-gmv-90-miliar-pada-tahun-2024/) | VERIFIED |
| SRC-014 | [JDIH BPK - Permendag No. 31 Tahun 2023 (PMSE)](https://peraturan.bpk.go.id/Details/265202/permendag-no-31-tahun-2023) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [01_BRAND_BUSINESS/FULFILLMENT_STRATEGY.md](FULFILLMENT_STRATEGY.md)
- [01_BRAND_BUSINESS/REVENUE_MODEL.md](REVENUE_MODEL.md)
- [22_DECISION_RECORDS/ADR-002-commerce-first.md](../22_DECISION_RECORDS/ADR-002-commerce-first.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Is a small sample-purchase budget approved per candidate product?
- Which marketplace(s) first?
