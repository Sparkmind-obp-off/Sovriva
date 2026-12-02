# MVP Roadmap

| Field | Value |
|---|---|
| Document ID | ZOV-21-003 |
| Version | 1.1 |
| Status | Draft — aligned to owner direction |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Owner direction recorded; release details remain subject to validation |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Owner-approved business direction

- Sales-channel strategy: hybrid — marketplaces plus ZOVRENA-owned storefront.
- Fulfillment strategy: supplier-fulfilled.
- Next stage: MVP planning and preparation.
- Marketplace API integration is not required for MVP; seller-centre operations remain manual initially.
- The owned storefront is staged; catalogue/read capability precedes any live transactional checkout.
- Supplier selection and live supplier-fulfilled order handling remain gated by qualification and owner approval.

## Release mapping

| Existing ROADMAP phase | Blueprint phase/release | Outcome |
|---|---|---|
| Phase 0 Repository and architecture foundation | P0 | Verify docs/code and establish a reliable local baseline |
| Phase 1 Runtime and identity spike | T1 | Validate Python Workers and LangGraph compatibility locally |
| Phase 2 Commerce foundation | T2-T3 | Implement core records, deterministic margin/scoring, approvals, audit |
| Phase 3 First agentic vertical slice | MVP-1 / T4 | Deliver mock-first research-to-owner-approval workflow |
| Phase 4 Provider adapters | T5 | Provider abstractions only; external providers remain disabled |
| Phase 5 Commerce channel readiness | MVP-2 / T6 | Owned-store catalogue plus manual marketplace listing/order references |
| Phase 6 Controlled transaction pilot | T7 | Supplier-fulfilled pilot only after supplier, marketplace, legal, economics, and operational gates |
| Expansion | After Pilot | Add SKUs, suppliers, and channels only from validated evidence |

## Release boundaries

**MVP-1 — Ops core:** owner can manage workspace, products, suppliers and offers; run mock product research; inspect deterministic score and margin; approve/reject recommendations; and inspect audit history.

**MVP-2 — Hybrid channel foundation:** owned storefront catalogue/read experience plus manual marketplace seller-centre operations with canonical product data and auditable listing references.

**Pilot:** limited real transactions with approved supplier fulfillment, one approved initial marketplace/channel, verified policies/fees, customer disclosures, support/return processes, and owner-approved budget.

No phase authorizes production deployment, remote D1 migrations, DNS changes, provider activation, marketplace publishing, supplier commitments, payments, or refunds by itself.

## Related documents

- [MVP Definition](../02_PRODUCT_STRATEGY/MVP_DEFINITION.md)
- [Decision Register](../00_FOUNDATION/DECISION_REGISTER.md)
- [Master Execution Plan](../23_IMPLEMENTATION_HANDOFF/MASTER_EXECUTION_PLAN.md)
- [Go-Live Readiness](GO_LIVE_READINESS.md)
