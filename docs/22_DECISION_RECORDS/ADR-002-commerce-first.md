# ADR-002 Commerce-first business direction

| Field | Value |
|---|---|
| Document ID | ZOV-22-003 |
| Version | 1.1 |
| Status | Accepted — owner decision |
| Owner role | Business Owner |
| Last updated | 2026-12-02 |
| Approval status | Owner-approved direction |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Section | Content |
|---|---|
| Context | ZOVRENA is a physical-goods business under VORLANT. Software is internal operating infrastructure, not a SaaS product. The owner selected a hybrid initial sales-channel strategy and supplier-fulfilled operations. |
| Decision | Commerce-first. Initial channel strategy is **hybrid: marketplace channels plus ZOVRENA-owned storefront**. Fulfillment strategy is **supplier-fulfilled**. The next stage is **MVP planning and preparation**. |
| Channel implementation | Marketplace seller-centre workflows are manual initially; no marketplace API or automated publishing is required for MVP. The owned storefront is staged, beginning with catalogue/read capability. Hybrid is the business direction, not a requirement to activate every channel or transactional feature simultaneously. |
| Fulfillment implementation | Research and qualify local supplier candidates. Supplier identity, direct-shipping capability, stock/dispatch terms, marketplace-policy compatibility, and return terms remain unselected/unverified until evidence is reviewed. |
| Alternatives | SaaS-first rejected; inventory-first is not the default because it conflicts with Rp0-first constraints; cross-border sourcing is not the initial default due regulatory, lead-time, and return complexity. |
| Consequences | Channel reach and owned-brand control can be developed together; operating complexity and reconciliation requirements increase. Supplier dependence and thinner margins remain material risks. |
| Verification requirements | Validate channel fees and rules, supplier reliability, end-to-end fulfillment, contribution margin, cancellations/returns, and customer outcomes during a controlled pilot. |
| Approval requirements | The strategic direction is owner-approved. Specific marketplace, supplier, SKU, budget, legal setup, payment/shipping method, public listing, production deployment, and live pilot each require separate validation and/or explicit owner approval. |

## Source references

Internal owner decision recorded in the ZOVRENA Decision Register.

## Related documents

- [Decision Register](../00_FOUNDATION/DECISION_REGISTER.md)
- [Master Execution Plan](../23_IMPLEMENTATION_HANDOFF/MASTER_EXECUTION_PLAN.md)
- [MVP Roadmap](../21_ROADMAP/MVP_ROADMAP.md)
- [Supplier Strategy](../01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md)
- [Marketplace Integration](../14_PROVIDER_INTEGRATION/MARKETPLACE_INTEGRATION.md)

## Open questions

- Which marketplace will be selected for the first pilot?
- Which product category/SKUs and supplier(s) pass qualification?
- What legal, payment, shipping, return, and customer-disclosure arrangements are approved for pilot?
