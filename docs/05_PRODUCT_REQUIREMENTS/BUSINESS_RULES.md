# Business Rules

| Field | Value |
|---|---|
| Document ID | ZOV-05-007 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Rule | Enforced in | Related FR |
|---|---|---|---|
| BR-R01 | Money is integer minor units (IDR has 0 decimals in practice but stored as minor units x100 for consistency with existing `supplier_cost_minor`) | Schema + domain | FR-014 |
| BR-R02 | Contribution margin floor default 20% after return reserve; below floor blocks product approval and price change approval unless owner overrides with note | Domain + approval | FR-014, FR-015, FR-016 |
| BR-R03 | Supplier offer freshness window default 72 h; stale offer blocks publication, approval and add-to-cart | Domain | FR-013, FR-017, FR-030 |
| BR-R04 | Product state transitions only as defined in PRODUCT_LIFECYCLE | Domain state machine | FR-006 |
| BR-R05 | Evidence item requires source URL, provider id, retrieved_at; minimum 3 accepted evidence items for 'recommend approve' | WF-01 validation node | FR-009, FR-010 |
| BR-R06 | Approvals: requester cannot approve own request when a second eligible approver exists; owner may self-approve in single-person pilot with explicit 'sole operator' flag recorded | Approval service | FR-016, FR-020 |
| BR-R07 | Financial approvals (price, refund, payment, provider activation with cost) are owner-only | Permission matrix | FR-015, FR-021, FR-037 |
| BR-R08 | Order is `paid` only through a verified payment webhook | Webhook handler | FR-033 |
| BR-R09 | Refunds always require human approval; never automatic | Approval service | FR-037 |
| BR-R10 | Return requests outside window are flagged, not auto-rejected | Support service | FR-037 |
| BR-R11 | Providers default disabled/mock; live mode requires enabled=true and owner approval (existing ProviderPolicy validation) | Provider registry | FR-021 |
| BR-R12 | Agent runs stop at budget exhaustion (calls, tokens, IDR estimate) | Graph budget guard | FR-040 |
| BR-R13 | Storefront shows only `published` products of active categories | Storefront query | FR-028 |
| BR-R14 | Category nesting max depth 3; categories in use cannot be deleted | Domain + schema RESTRICT | FR-005 |
| BR-R15 | Product media: JPEG/PNG/WebP, <= 5 MB, <= 10 per product | Media service | FR-007 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](FUNCTIONAL_REQUIREMENTS.md)
- [08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md](../08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
