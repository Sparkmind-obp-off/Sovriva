# North Star Metric

| Field | Value |
|---|---|
| Document ID | ZOV-02-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## North Star Metric (proposal)
**Weekly Profitable Fulfilled Orders (PFO)**: the number of orders in a week that were (1) delivered, (2) not refunded/returned within the return window, and (3) had positive contribution margin after supplier cost, shipping, platform fees, payment fees and return reserve.

## Why this metric
| Candidate | Rejected/accepted reason |
|---|---|
| GMV / revenue | Rejected as primary: rewards unprofitable or refunded sales |
| Orders placed | Rejected: ignores fulfillment failure |
| Contribution margin (Rp) | Strong but can be driven by few large orders; used as input metric |
| Repeat purchase rate | Lagging; needs months of data; input metric |
| **PFO** | Accepted: combines demand, fulfillment reliability, customer satisfaction (no refund) and profitability |

## Input metrics tree
```mermaid
graph TD
  PFO[Weekly PFO] --> D[Paid orders]
  PFO --> R[Fulfillment reliability: delivered / paid]
  PFO --> Q[Quality: 1 - refund/return rate]
  PFO --> P[Share of orders with positive contribution]
  D --> T[Traffic x conversion]
  D --> RP[Repeat purchase]
  P --> CM[Contribution margin per order]
```

## Definition details
- Unit: orders, ISO week (Monday 00:00 Asia/Jakarta).
- PFO is finalized after the return window closes (e.g. 7 days after delivery); a provisional PFO is shown before that.
- Guardrails: refund+return rate, on-time delivery, customer complaints, cash contribution.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [02_PRODUCT_STRATEGY/SUCCESS_METRICS.md](SUCCESS_METRICS.md)
- [19_ANALYTICS_METRICS/BUSINESS_KPI_FRAMEWORK.md](../19_ANALYTICS_METRICS/BUSINESS_KPI_FRAMEWORK.md)

## Related requirements

FR-023, FR-024

## Open questions

- Return window length (7 days proposed)?
