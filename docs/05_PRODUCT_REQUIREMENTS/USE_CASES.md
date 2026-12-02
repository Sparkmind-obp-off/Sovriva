# Use Cases

| Field | Value |
|---|---|
| Document ID | ZOV-05-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## UC-01 Run product research to approval
- **Actors:** Operator (primary), Owner (approver), WF-01 (system)
- **Preconditions:** Operator authenticated; workspace active; providers in mock mode or approved live mode.
- **Main flow:** 1) Operator submits request (FR-008). 2) WF-01 validates input, plans, collects evidence (FR-009). 3) Evidence validated; rubric score computed (FR-010); margin computed (FR-014). 4) Recommendation produced; graph interrupts at human approval. 5) Owner approves with note (FR-016). 6) Graph resumes; product -> `approved`; audit events written.
- **Alternatives:** 3a evidence < 3 -> recommendation 'needs_evidence'. 5a owner rejects -> product `rejected`. 5b run cancelled -> not resumable.
- **Postconditions:** research record, evidence, approval, audit events persisted.

## UC-02 Qualify supplier
Operator completes checklist (FR-012) -> WF-02 score + summary -> approval -> supplier `approved` or remains `under_review`.

## UC-03 Change live price
Operator proposes -> WF-07 margin check -> approval by owner (financial) -> new Price row valid_from now -> storefront shows new price -> audit.

## UC-04 Publish product
Request publish (FR-017) -> readiness checks -> owner approval -> `published` -> visible in storefront (FR-028).

## UC-05 Customer purchase
Browse -> PDP -> cart -> checkout (FR-032) -> payment (FR-033) -> fulfillment (FR-026) -> tracking (FR-034).

## UC-06 Handle return
Customer request (FR-037) -> ticket + return request -> operator review -> owner approves refund -> payment provider refund (manual in Pilot) -> audit.

## UC-07 Provider activation
Owner requests activation (FR-021) -> approval record with cost class and limits -> secret set via `wrangler secret put` by owner -> provider mode live with daily limit -> kill switch available.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](FUNCTIONAL_REQUIREMENTS.md)
- [12_LANGGRAPH/GRAPH_DESIGN.md](../12_LANGGRAPH/GRAPH_DESIGN.md)

## Related requirements

FR-008, FR-010, FR-012, FR-015, FR-016, FR-017, FR-021, FR-032, FR-037

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
