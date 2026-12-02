# Risks and Blockers

| Field | Value |
|---|---|
| Document ID | ZOV-21-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Blocker | Blocks | Owner action |
|---|---|---|---|
| BL-01 | Blueprint not yet approved | All implementation | Review and approve/annotate |
| BL-02 | Runtime spike not executed (TR-01/TR-02) | LangGraph in Workers | Authorize spike |
| BL-03 | Clerk instance/keys not provided | Auth | Create Clerk app, provide keys via secrets |
| BL-04 | D1/R2 resources not created | Persistence | Approve resource creation |
| BL-05 | Categories not selected | Pilot | Approve desk research + interviews |
| BL-06 | Legal entity / KYC unknown | Payments | Confirm entity |
| BL-07 | Legal review not done | Pilot | Decide on legal advisor (may be paid) |

See also BUSINESS_RISK_REGISTER and TECHNICAL_RISK_REGISTER.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md](../01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md)
- [07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md](../07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
