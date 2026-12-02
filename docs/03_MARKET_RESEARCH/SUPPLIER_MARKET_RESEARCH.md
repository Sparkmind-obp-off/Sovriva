# Supplier Market Research Plan

| Field | Value |
|---|---|
| Document ID | ZOV-03-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Status: not executed; no suppliers contacted (prohibited in this phase).

## Desk research steps
1. For each shortlisted SKU, identify >= 3 potential local suppliers from public listings/directories.
2. Record public facts only: location, store age, rating, response rate (as displayed), dropship availability, shipping origin.
3. Classify as candidate; contact only after owner approval (EXTERNAL_ACTION_POLICY).
4. Qualification via WF-02 and the scorecard in SUPPLIER_STRATEGY.md.

## Data captured (maps to `suppliers` and `supplier_offers`)
name, website_url, country_code=ID, fulfillment_model, supplier_cost_minor, shipping_cost_minor, stock_quantity (as displayed), lead_time_days, source_url, checked_at.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md](../01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md)
- [10_DATA_ARCHITECTURE/DATA_DICTIONARY.md](../10_DATA_ARCHITECTURE/DATA_DICTIONARY.md)

## Related requirements

FR-011, FR-013

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
