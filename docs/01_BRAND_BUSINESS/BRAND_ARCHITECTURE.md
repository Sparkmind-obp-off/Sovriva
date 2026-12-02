# Brand Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-01-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Structure
```mermaid
graph TD
  V[VORLANT - parent brand / holding identity] --> Z[ZOVRENA - physical multi-category commerce]
  Z --> S[ZOVRENA Store - zovrena.biz.id]
  Z --> M[ZOVRENA marketplace shops - proposed]
  Z --> O[ZOVRENA Ops - internal software, not sold]
```

## Rules
1. Customer-facing touchpoints use **ZOVRENA** only; VORLANT appears in legal footer ('ZOVRENA adalah bagian dari VORLANT') once the legal entity relationship is confirmed.
2. Internal software is named 'ZOVRENA Ops' in UI; it is not marketed externally (ADR-002).
3. Product categories never become sub-brands in MVP; category names are descriptive (e.g. 'Rumah & Dapur').
4. Supplier brands may appear on product pages only as factual product attributes.

## Endorsement level
Endorsed brand model: VORLANT is a light endorser, not a master brand. Rationale: VORLANT may host other ventures; ZOVRENA's risk (product complaints) should not propagate upward.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [01_BRAND_BUSINESS/BRAND_IDENTITY.md](BRAND_IDENTITY.md)
- [22_DECISION_RECORDS/ADR-001-brand-identity.md](../22_DECISION_RECORDS/ADR-001-brand-identity.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Is VORLANT a registered legal entity (PT/CV) that will be the seller of record?
