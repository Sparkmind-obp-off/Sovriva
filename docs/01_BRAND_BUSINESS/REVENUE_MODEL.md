# Revenue Model and Unit Economics

| Field | Value |
|---|---|
| Document ID | ZOV-01-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Revenue
Single stream in MVP: product sales margin. No subscriptions, ads revenue, or SaaS licensing (ADR-002).

## Unit economics formula (implemented deterministically - `src/zovrena/commerce/margin.py`)
```
contribution = selling_price - (supplier_cost + shipping_cost + platform_fee + payment_fee + other_cost)
contribution_margin_% = contribution / selling_price * 100
```
Proposed extension (not implemented): `return_reserve = selling_price * expected_return_rate`, `packaging`, `shipping_subsidy`, marketplace fees as basis points.

## Worked example (illustrative numbers, not research results)
| Line | Owned storefront (QRIS) | Marketplace (assumed 8% total fees) |
|---|---|---|
| Selling price | Rp100.000 | Rp100.000 |
| Supplier cost | Rp55.000 | Rp55.000 |
| Shipping subsidy | Rp5.000 | Rp5.000 |
| Platform fee | Rp0 | Rp8.000 (assumption - verify per marketplace) |
| Payment fee | Rp700 (QRIS 0.7%, Midtrans list price SRC-012) | included above |
| Return reserve (3%) | Rp3.000 | Rp3.000 |
| Contribution | Rp36.300 (36.3%) | Rp29.000 (29.0%) |

## Pricing policy (proposal)
- Margin floor: 20% contribution after return reserve (configurable FR-027).
- Price changes require approval (FR-015).
- Never price below landed cost; promotions require approval and must keep contribution >= 0.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-012 | [Midtrans - Biaya](https://midtrans.com/id/biaya) | VERIFIED |
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [02_PRODUCT_STRATEGY/NORTH_STAR.md](../02_PRODUCT_STRATEGY/NORTH_STAR.md)
- [05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md](../05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md)

## Related requirements

FR-014, FR-015, FR-027

## Open questions

- Actual marketplace fee schedules for the chosen marketplace (must be verified from official seller centre).
