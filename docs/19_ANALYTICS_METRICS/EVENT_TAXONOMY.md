# Event Taxonomy

| Field | Value |
|---|---|
| Document ID | ZOV-19-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Data Governance Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Event | Source | Key properties | PII |
|---|---|---|---|
| session_started | client | anonymous_id_hash, referrer, utm_* | No |
| pdp_viewed | client/server | product_id, variant_id | No |
| search_performed | server | query (truncated), results_count | No |
| cart_item_added | server | variant_id, qty | No |
| checkout_started | server | cart_value_minor | No |
| order_created | server | order_id, total_minor | No (ids only) |
| payment_succeeded / payment_failed | server | order_id, method | No |
| order_shipped / order_delivered | server | order_id, supplier_id | No |
| return_requested / refund_approved | server | order_id, reason_code | No |
| research_started / research_completed | server | run_id, score | No |
| approval_decided | server | approval_id, type, decision | No |
| provider_called | server | provider_id, units, est_cost_minor | No |

Naming: object_action, snake_case, past tense.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [08_BACKEND_ARCHITECTURE/EVENT_MODEL.md](../08_BACKEND_ARCHITECTURE/EVENT_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
