# Refund and Return Operations

| Field | Value |
|---|---|
| Document ID | ZOV-20-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Operations Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Step | Who | Rule |
|---|---|---|
| Receive request | System | Ticket + return_request; outside_window flagged |
| Review evidence (photos) | Operator | Within 1 business day |
| Decide eligibility | Operator proposes | Policy (defect/wrong item/missing) |
| Approve refund | Owner | Always human (BR-R09) |
| Execute refund | Owner (payment dashboard) or approved adapter | Amount <= paid; audit |
| Supplier claim | Operator | Per supplier terms |

Policy draft (proposal, legal review needed): 7 days after delivery for defective/wrong/missing items; change-of-mind returns not accepted in pilot unless required by law.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [04_CUSTOMER_EXPERIENCE/POST_PURCHASE_EXPERIENCE.md](../04_CUSTOMER_EXPERIENCE/POST_PURCHASE_EXPERIENCE.md)

## Related requirements

FR-037

## Open questions

- Final return policy and legal check.
