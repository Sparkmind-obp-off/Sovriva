# ZOVRENA Decision Register

| Field | Value |
|---|---|
| Document ID | ZOV-00-013 |
| Version | 1.0 |
| Status | Owner decisions recorded; supporting details remain open |
| Owner role | Business Owner |
| Last updated | 2026-12-02 |

> This register records explicit owner decisions. A strategic decision does not imply that a supplier, marketplace, payment provider, integration, legal arrangement, or production deployment has been selected or activated.

## Owner-locked decisions

| ID | Decision area | Decision | Implication | Status |
|---|---|---|---|---|
| ZD-001 | Parent and brand relationship | ZOVRENA is a physical-products child brand under VORLANT | Keep ZOVRENA's product and commerce scope focused on physical goods | Owner-locked |
| ZD-002 | Business direction | Commerce-first; software is internal operating infrastructure, not a SaaS product | Prioritize sourcing, product validation, selling, fulfillment, and customer outcomes | Owner-locked |
| ZD-003 | Initial sales channels | Hybrid: marketplace channels plus ZOVRENA-owned storefront | Design operating procedures for both. Marketplace seller-centre operations remain manual initially; owned storefront is delivered in staged releases | Owner-locked |
| ZD-004 | Fulfillment model | Supplier-fulfilled / supplier-direct fulfillment | Prioritize local supplier research and qualification; avoid inventory purchases as the default starting model | Owner-locked |
| ZD-005 | Next execution stage | Proceed to MVP planning and preparation | Convert the approved direction into scoped releases, dependencies, tests, and approval gates; do not interpret this as permission to deploy | Owner-locked |
| ZD-006 | Resource policy | Rp0-first; no paid resources without explicit approval | Prefer free/local/mock workflows; disclose any unavoidable cost before use | Owner-locked |
| ZD-007 | External actions | Human approval required for consequential external actions | No supplier outreach, marketplace publication, paid purchase, payment/refund, production mutation, DNS change, or deployment without explicit approval | Owner-locked |
| ZD-008 | Provider posture | Mock-first; external integrations disabled by default | Build/test provider contracts with mocks until individually approved | Owner-locked |

## Decision boundaries and unresolved details

The following are not decided by ZD-003 through ZD-005:

- Which marketplace is the first channel, which seller account is used, and its fee/commission schedule.
- Whether marketplace and owned-store transactions become live at the same time. Hybrid is the channel strategy; releases may be staged.
- Supplier identity, SKU/category, supplier pricing, service level, return terms, stock feed, and backup supplier.
- Whether supplier-direct fulfillment is operationally possible for the selected product and marketplace rules.
- Seller of record, business/legal setup, tax treatment, consumer disclosures, and final return/refund policy.
- Payment and shipping providers, API integrations, and any paid service.
- Production hosting, DNS, database migrations, and go-live date.

These remain validation tasks or owner decisions. No proposed default in another document overrides this register.

## MVP interpretation

1. MVP-1 remains an internal operations core: supplier/product records, mock research, deterministic scoring and margin calculations, approval workflow, and audit trail.
2. Marketplace workflows are initially manual in seller centres. ZOVRENA Ops may record listing references and order/fulfillment status where supported by approved requirements.
3. The owned storefront is staged as a read/catalogue experience before any transaction capability is enabled.
4. Supplier-fulfilled order execution is not activated until supplier qualification, marketplace policy compatibility, customer disclosure, refund/return handling, and owner approval are complete.
5. No automated marketplace listing, supplier order placement, customer messaging, payment capture, refund, or shipping purchase is included without a separate explicit approval.

## Change control

Any change to an owner-locked decision must be explicitly approved by the owner and recorded here with date, rationale, and affected documents. Technical recommendations and generated plans are proposals unless the owner accepts them.

## Related documents

- [ADR-002 Commerce-first business direction](../22_DECISION_RECORDS/ADR-002-commerce-first.md)
- [Assumptions and Open Questions](ASSUMPTIONS_AND_OPEN_QUESTIONS.md)
- [MVP Roadmap](../21_ROADMAP/MVP_ROADMAP.md)
- [Master Execution Plan](../23_IMPLEMENTATION_HANDOFF/MASTER_EXECUTION_PLAN.md)
