# Assumptions and Open Questions

| Field | Value |
|---|---|
| Document ID | ZOV-00-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Assumptions
See 01_BRAND_BUSINESS/BUSINESS_ASSUMPTIONS.md (BA-01..07) and 07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md.

## Open questions (owner decisions)
| ID | Question | Blocks | Proposed default |
|---|---|---|---|
| OQ-01 | Approve the blueprint (or annotate changes)? | All implementation | - |
| OQ-02 | Approve starting model: local supplier-fulfilled, marketplace-first + owned store? | ADR-002 | Yes |
| OQ-03 | Which marketplace first? | Pilot | One marketplace with verified fee schedule |
| OQ-04 | Authorize runtime spike (local only, Rp0)? | ADR-005 | Yes |
| OQ-05 | If LangGraph exceeds Free CPU, accept Workers Paid (USD 5/month) or local agent runner? | ADR-005 | Decide after spike |
| OQ-06 | Provide Clerk instance and keys? | Auth | - |
| OQ-07 | Approve frontend split (server-rendered store, SPA ops)? | Frontend | Yes |
| OQ-08 | Legal entity (seller of record) and legal review approach? | Pilot | - |
| OQ-09 | Payment provider for Pilot? | Pilot | Midtrans candidate |
| OQ-10 | Sample-purchase budget per candidate product? | Supplier qualification | - |
| OQ-11 | Return policy terms? | Pilot | 7 days defects/wrong/missing |
| OQ-12 | Tagline, logo, color/font approval? | Store design | Proposal in DESIGN_DIRECTION |
| OQ-13 | Ops on subdomain (ops.zovrena.biz.id)? | DNS | Yes |
| OQ-14 | Is the Cloudflare zone for zovrena.biz.id active in the owner account? | Deployment | - |
Per-document open questions are listed at the end of each document and aggregated in DOCUMENTATION_COMPLETENESS.md.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [00_FOUNDATION/STAKEHOLDER_AND_APPROVAL_MODEL.md](STAKEHOLDER_AND_APPROVAL_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
