# Supplier Metrics

| Field | Value |
|---|---|
| Document ID | ZOV-19-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Metric | Definition |
|---|---|
| Fulfillment rate | orders shipped by supplier / orders forwarded |
| On-time ship rate | shipped within promised lead time / shipped |
| On-time delivery | delivered by ETA / delivered |
| Defect rate | returns with reason defective / delivered |
| Price stability | count of cost changes > 5% per 30 days |
| Supplier reliability score | weighted: 40% on-time ship, 30% defect (inverse), 20% fulfillment rate, 10% responsiveness |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md](../01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
