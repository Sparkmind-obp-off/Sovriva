# Assumptions and Open Questions

| Field | Value |
|---|---|
| Document ID | ZOV-00-006 |
| Version | 1.1 |
| Status | Draft — open items tracked |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Owner direction recorded; remaining questions pending |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Assumptions
See 01_BRAND_BUSINESS/BUSINESS_ASSUMPTIONS.md (BA-01..07) and 07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md. Owner-locked decisions are recorded separately in [DECISION_REGISTER.md](DECISION_REGISTER.md).

## Owner decisions resolved

| ID | Decision | Resolution |
|---|---|---|
| OQ-02 | Approve starting sales/fulfillment model | **Resolved 2026-12-02:** hybrid sales channels (marketplaces + owned storefront), supplier-fulfilled model. See ZD-003/ZD-004 and ADR-002. |
| OQ-15 | Choose next stage | **Resolved 2026-12-02:** proceed to MVP planning/preparation. This is not production deployment authorization. |

## Open questions (owner decisions)

| ID | Question | Blocks | Proposed default / next step |
|---|---|---|---|
| OQ-01 | Approve the full blueprint or annotate changes beyond the decisions already recorded? | Final blueprint approval | Review after architecture validation |
| OQ-03 | Which marketplace first? | Pilot | Compare policy, fees, category fit, logistics, seller eligibility; select one |
| OQ-04 | Authorize runtime spike (local only, Rp0)? | LangGraph implementation | Prepare local-only spike; no production changes |
| OQ-05 | If LangGraph exceeds Free CPU, what is the acceptable fallback? | Runtime placement | Measure first; no paid upgrade without explicit approval |
| OQ-06 | Provide/approve Clerk instance and keys? | Production auth integration | Keep local/mock auth boundary until approved |
| OQ-07 | Approve frontend split (server-rendered store, SPA ops)? | Frontend architecture | Validate against runtime and MVP needs |
| OQ-08 | Seller of record/legal entity and legal review approach? | Live pilot | Research obligations and obtain owner/legal review |
| OQ-09 | Payment provider for Pilot? | Live checkout | Compare providers and costs; do not activate |
| OQ-10 | Sample-purchase budget per candidate product? | Physical supplier qualification | No purchase until explicit budget approval |
| OQ-11 | Final return/refund policy terms? | Live transactions | Draft policy from verified legal, marketplace, and supplier requirements |
| OQ-12 | Tagline, logo, color/font approval? | Public brand launch | Owner review of design proposal |
| OQ-13 | Ops on subdomain (ops.zovrena.biz.id)? | DNS / deployment | Defer DNS decision until deployment approval |
| OQ-14 | Is the Cloudflare zone for zovrena.biz.id active in the owner account? | Production deployment | Verify in account only when deployment preparation is authorized |
| OQ-16 | Which initial product category and SKU(s) should enter the pilot? | Product and supplier qualification | Evidence-based shortlist; owner selects |
| OQ-17 | Which supplier(s) meet quality, dispatch, price, stock, and return requirements? | Supplier-fulfilled pilot | Public research first; no contact or commitment without approval |
| OQ-18 | Which channel(s) will be activated first for live orders, and when? | Pilot launch | Keep hybrid strategy; stage activation by readiness |

Per-document open questions are listed at the end of each document and aggregated in DOCUMENTATION_COMPLETENESS.md.

---

## Related documents

- [Decision Register](DECISION_REGISTER.md)
- [Stakeholder and Approval Model](STAKEHOLDER_AND_APPROVAL_MODEL.md)
- [Master Execution Plan](../23_IMPLEMENTATION_HANDOFF/MASTER_EXECUTION_PLAN.md)
