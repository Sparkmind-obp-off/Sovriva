# Business Risk Register

| Field | Value |
|---|---|
| Document ID | ZOV-01-011 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| BR-01 | No product/category reaches profitable demand | Medium | High | Evidence-led research; small pilots; kill criteria | Owner |
| BR-02 | Supplier quality failure damages trust | High | High | Sample inspection; qualification; backup supplier | Operator |
| BR-03 | Supplier stock/price changes cause overselling or losses | High | Medium | Freshness window; approval blocked on stale data | Operator |
| BR-04 | Marketplace policy/fee changes erode margin | Medium | Medium | Multi-channel; fee parameters in settings | Owner |
| BR-05 | Regulatory non-compliance (PMSE licensing, consumer protection, PDP, product certification) | Medium | High | Legal review before launch; compliance flags per product | Owner |
| BR-06 | Brand/trademark conflict discovered later | Low-Medium | High | Formal screening/filing decision | Owner |
| BR-07 | Low owned-store traffic | High | Medium | Marketplace-first; organic content | Owner |
| BR-08 | Payment fraud / chargebacks | Low-Medium | Medium | Gateway fraud tools; manual review for high value | Admin |
| BR-09 | Returns/refund costs exceed reserve | Medium | Medium | Return reserve in margin; category selection avoids fragile/size-sensitive items early | Owner |
| BR-10 | Over-reliance on AI recommendations | Medium | High | Mandatory human approval; deterministic scoring; evidence provenance | Owner |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md](../07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md)
- [21_ROADMAP/RISKS_AND_BLOCKERS.md](../21_ROADMAP/RISKS_AND_BLOCKERS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
