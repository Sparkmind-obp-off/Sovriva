# Product Prioritization Method

| Field | Value |
|---|---|
| Document ID | ZOV-02-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Method
1. Hard gates: legal/safety, Rp0 policy, human-approval policy. Anything failing is out.
2. MoSCoW per release (05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md).
3. Within a MoSCoW bucket, RICE-lite: (Reach x Impact x Confidence) / Effort, scored 1-5 each.

## Sequencing rationale
Identity & authorization -> data model -> research/approval loop -> storefront read -> transactions. Each step depends on the previous for safety (cannot sell what cannot be approved; cannot approve without identity).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md](../05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md)
- [21_ROADMAP/IMPLEMENTATION_SEQUENCE.md](../21_ROADMAP/IMPLEMENTATION_SEQUENCE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
