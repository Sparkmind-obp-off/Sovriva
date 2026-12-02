# Customer Lifecycle

| Field | Value |
|---|---|
| Document ID | ZOV-04-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
stateDiagram-v2
  [*] --> Visitor
  Visitor --> Shopper: adds to cart
  Shopper --> FirstTimeCustomer: first paid order
  FirstTimeCustomer --> RepeatCustomer: second paid order within 90 days
  RepeatCustomer --> Loyal: 3+ orders / 180 days
  FirstTimeCustomer --> AtRisk: no order 90 days
  RepeatCustomer --> AtRisk: no order 120 days
  AtRisk --> RepeatCustomer: reactivated
  AtRisk --> Lapsed: no order 180 days
```
| Stage | Objective | Action (consent-based) |
|---|---|---|
| Visitor | Convert | Clear PDP, trust signals |
| FirstTimeCustomer | Delight, prevent refund | Proactive shipping updates, usage tips |
| RepeatCustomer | Increase frequency | Relevant restock reminders (consented) |
| AtRisk | Reactivate | One respectful reminder; no spam |
Thresholds are proposals; derived from Order data (no separate lifecycle table needed in MVP).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/RETENTION_STRATEGY.md](RETENTION_STRATEGY.md)
- [19_ANALYTICS_METRICS/CUSTOMER_METRICS.md](../19_ANALYTICS_METRICS/CUSTOMER_METRICS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
