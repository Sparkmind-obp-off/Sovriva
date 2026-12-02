# Product Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-02-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Strategic bets
1. **Ops before storefront.** The first software milestone is internal research-to-approval (MVP-1), because the business cannot list products before it can select them responsibly.
2. **Marketplace-first selling, owned storefront second (MVP-2).** The owned storefront is built when there are approved products to sell.
3. **Deterministic core, AI at the edges.** Pricing, permissions, inventory and state transitions are code; LLMs summarize and draft.
4. **Mock-first integrations.** Every provider ships with a deterministic mock; live use requires approval.

## Releases
| Release | Scope | Gate |
|---|---|---|
| MVP-1 Ops core | Auth, workspace, catalog, suppliers, research WF-01 (mock), margin, approvals, audit, provider registry | All MVP-1 Must FRs pass acceptance tests |
| MVP-2 Storefront read | Public catalog, PDP, gallery, search, cart (no live payment) | Approved products exist |
| Pilot | Checkout, payment provider (approved), orders, fulfillment, support, returns | Legal + payment + supplier readiness (GO_LIVE_READINESS) |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [02_PRODUCT_STRATEGY/MVP_DEFINITION.md](MVP_DEFINITION.md)
- [21_ROADMAP/PRODUCT_ROADMAP.md](../21_ROADMAP/PRODUCT_ROADMAP.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
