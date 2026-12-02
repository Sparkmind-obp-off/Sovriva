# Fulfillment Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-01-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Recommended start: local supplier-fulfilled
Order flow: customer pays -> ZOVRENA forwards order to supplier (manual in pilot) -> supplier packs with ZOVRENA packing slip (no supplier invoice/price inside) -> courier -> tracking number entered (FR-026).

## Requirements on suppliers
| Requirement | Why | Verification |
|---|---|---|
| Ships within 1-2 business days | Delivery SLA | Test order + history |
| Provides tracking number same day | Order tracking | Qualification checklist |
| Neutral packaging / ZOVRENA slip | Brand experience | Sample order photo |
| Accepts defective-item returns | Refund policy | Written terms (screenshot/doc) |
| Stable stock reporting | Avoid overselling | Offer freshness (FR-013) |

## Evolution triggers to hybrid
SKU sells >= N units/week for 4 weeks (N set by owner), supplier defect rate > threshold, or delivery reliability < 90% -> evaluate buffer stock (requires capital approval).

## Courier strategy
Pilot uses supplier's courier or marketplace logistics. Direct courier API integration is deferred (14_PROVIDER_INTEGRATION/SHIPPING_INTEGRATION.md).

## Risks
Overselling, late shipping, damaged goods, supplier sending its own branded invoice, COD refusal (if COD offered via marketplace).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md](SUPPLIER_STRATEGY.md)
- [20_OPERATIONS/FULFILLMENT_OPERATIONS.md](../20_OPERATIONS/FULFILLMENT_OPERATIONS.md)

## Related requirements

FR-013, FR-026

## Open questions

- Value of N for hybrid trigger?
- Will COD be offered (only via marketplace in pilot)?
