# Acceptance Criteria

| Field | Value |
|---|---|
| Document ID | ZOV-05-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | QA and Test Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Format: Given/When/Then. Each AC maps to exactly one FR and to a test case (TC-xxx where xxx = FR number).

| AC | FR | Criterion | Test case |
|---|---|---|---|
| AC-001 | FR-001 | Given no token, when any /api/v1 operations endpoint is called, then HTTP 401 `auth.session_required` is returned and nothing is read. | TC-001 |
| AC-002 | FR-001 | Given an expired or wrongly signed token, when it is presented, then HTTP 401 `auth.session_invalid` is returned. | TC-001 |
| AC-003 | FR-002 | Given an authenticated user with no workspace, when onboarding completes, then exactly one workspace and one `owner` membership exist and an audit event is written. | TC-002 |
| AC-004 | FR-003 | Given an admin, when they try to assign the owner role, then HTTP 403 `authz.forbidden` is returned and an audit event records the denial. | TC-003 |
| AC-005 | FR-003 | Given a suspended member, when they call any endpoint, then HTTP 403 is returned. | TC-003 |
| AC-006 | FR-004 | Given a user of workspace A, when they request a resource of workspace B, then HTTP 404 is returned (no existence leak). | TC-004 |
| AC-007 | FR-004 | Given an analyst, when they call a mutating endpoint, then HTTP 403 is returned. | TC-004 |
| AC-008 | FR-005 | Given a category with products, when deletion is requested, then it is refused (`category.in_use`) and only deactivation is allowed. | TC-005 |
| AC-009 | FR-006 | Given a product in `candidate`, when a PATCH sets status `published`, then HTTP 409 `product.invalid_transition` is returned. | TC-006 |
| AC-010 | FR-006 | Given any status change, then an audit event with before/after status is stored. | TC-006 |
| AC-011 | FR-007 | Given a 6 MB file, when uploaded, then HTTP 413 `media.too_large` is returned and nothing is written to R2. | TC-007 |
| AC-012 | FR-008 | Given a valid request with `Idempotency-Key`, when it is posted twice, then only one research run exists and both responses carry the same run_id. | TC-008 |
| AC-013 | FR-009 | Given an evidence item without a source URL or provider id, when validation runs, then it is rejected and counted in `evidence_rejected`. | TC-009 |
| AC-014 | FR-010 | Given identical evidence and costs, when scoring runs twice, then the score is identical (determinism). | TC-010 |
| AC-015 | FR-011 | Given a supplier referenced by an offer, when deletion is attempted, then it is refused (schema RESTRICT) and pausing is offered. | TC-011 |
| AC-016 | FR-012 | Given a qualification with any mandatory item missing, when submitted for approval, then status stays `under_review` and the missing items are listed. | TC-012 |
| AC-017 | FR-013 | Given an offer with checked_at older than 72 h, when it is used in a margin calculation, then the result carries `stale_inputs=true` and approval is blocked. | TC-013 |
| AC-018 | FR-014 | Given price 100000, supplier 60000, shipping 5000, platform 5000, payment 2000, then contribution = 28000 and margin = 28.00% (matches existing test). | TC-014 |
| AC-019 | FR-015 | Given an operator submits a price change, then the live price is unchanged until an owner/admin approves it. | TC-015 |
| AC-020 | FR-016 | Given a pending approval, when an analyst tries to decide it, then HTTP 403 is returned. | TC-016 |
| AC-021 | FR-016 | Given an approval decided twice, then the second call returns 409 `approval.already_decided`. | TC-016 |
| AC-022 | FR-017 | Given a product whose supplier is not approved, when a publish request is made, then HTTP 422 `product.not_ready` lists the failing checks. | TC-017 |
| AC-023 | FR-018 | Given 3 runs in workspace A and 2 in B, when an A operator lists runs, then exactly 3 are returned. | TC-018 |
| AC-024 | FR-019 | Given a cancelled run, when an approval decision arrives for it, then it is rejected with 409 `agent_run.not_resumable`. | TC-019 |
| AC-025 | FR-020 | Given approvals older than 48 h, then they are highlighted as overdue in the queue response (`overdue=true`). | TC-020 |
| AC-026 | FR-021 | Given default configuration, then every external provider reports enabled=false, mode=mock (matches existing test). | TC-021 |
| AC-027 | FR-022 | Given any successful mutating API call, then exactly one audit event with the request correlation_id exists. | TC-022 |
| AC-028 | FR-023 | Given no orders yet, then PFO shows 0 with an explanatory empty state rather than an error. | TC-023 |
| AC-029 | FR-024 | Given events for a date range, then funnel counts are monotonic non-increasing by stage. | TC-024 |
| AC-030 | FR-025 | Given a paid order, when cancellation is requested, then an approval request is created and the order stays `paid`. | TC-025 |
| AC-031 | FR-026 | Given a fulfillment past ETA by 48 h without update, then it is flagged `exception_late`. | TC-026 |
| AC-032 | FR-027 | Given an operator, when they change the margin floor, then HTTP 403 is returned (owner/admin only). | TC-027 |
| AC-033 | FR-028 | Given a product in `approved` (not published), then it never appears in any storefront response. | TC-028 |
| AC-034 | FR-029 | Given a query with no match, then an empty result with suggested categories is returned (HTTP 200). | TC-029 |
| AC-035 | FR-030 | Given a variant whose offer is stale, then the PDP shows 'availability being confirmed' and disables add-to-cart. | TC-030 |
| AC-036 | FR-031 | Given a price change after add-to-cart, when the cart is viewed, then the new price and a change notice are shown. | TC-031 |
| AC-037 | FR-032 | Given the same Idempotency-Key submitted twice, then one order is created. | TC-032 |
| AC-038 | FR-032 | Given a payment provider in mock mode, then the order is marked `pending_payment` and the UI states that payment is not live. | TC-032 |
| AC-039 | FR-033 | Given a webhook with an invalid signature, then HTTP 401 is returned and payment status is unchanged. | TC-033 |
| AC-040 | FR-034 | Given an order of another customer, then HTTP 404 is returned. | TC-034 |
| AC-041 | FR-035 | Given a data deletion request, then an operator task is created and the customer receives an acknowledgement with reference id. | TC-035 |
| AC-042 | FR-036 | Given a ticket, then the customer receives a ticket reference and expected response time from settings. | TC-036 |
| AC-043 | FR-037 | Given a request outside the return window, then it is accepted as a ticket but flagged `outside_window` for human review (never auto-rejected). | TC-037 |
| AC-044 | FR-038 | Given a generated draft, then no outbound message exists until a human presses send. | TC-038 |
| AC-045 | FR-039 | Given a draft containing a claim not present in evidence (e.g. 'BPOM certified'), then it is flagged `unverified_claim`. | TC-039 |
| AC-046 | FR-040 | Given a run whose budget is exhausted, then the next provider call is not made and the run ends `halted_budget`. | TC-040 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [18_TESTING_QUALITY/ACCEPTANCE_TESTING.md](../18_TESTING_QUALITY/ACCEPTANCE_TESTING.md)
- [23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md](../23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
