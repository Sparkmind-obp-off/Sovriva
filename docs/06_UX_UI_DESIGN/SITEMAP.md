# Sitemap

| Field | Value |
|---|---|
| Document ID | ZOV-06-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
graph TD
  H[Homepage C01] --> CL[Categories C02] --> PL[Product listing C04] --> PD[Product detail C05]
  H --> SR[Search C03] --> PD
  PD --> G[Gallery C06]
  PD --> CA[Cart C07] --> CO[Checkout C08] --> PS[Payment status C09] --> OC[Confirmation C10] --> OT[Tracking C11]
  H --> AC[Account C12] --> PH[Purchase history C13] --> OT
  H --> SU[Support C14]
  OT --> RT[Returns C15]
```
```mermaid
graph TD
  L[Login O01] --> ON[Onboarding O02] --> WS[Workspace setup O03] --> D[Dashboard O04]
  D --> PC[Catalog O05] --> PDM[Product mgmt O06]
  D --> CM[Categories O07]
  D --> RS[Research O08] --> OPP[Opportunity O09] --> AQ[Approval queue O17]
  D --> SD[Suppliers O10] --> SP[Supplier profile O11] --> SQ[Qualification O12] --> AQ
  D --> MC[Margin O13] --> AQ
  AQ --> PA[Product approval O14]
  D --> AR[Agent runs O15] --> ARD[Run detail O16]
  D --> OO[Orders O18] --> FM[Fulfillment O19]
  D --> AN[Analytics O20]
  D --> PR[Providers O21]
  D --> RP[Members O22]
  D --> AU[Audit O23]
  D --> ST[Settings O24]
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md](INFORMATION_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
