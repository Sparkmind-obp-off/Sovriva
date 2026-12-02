# Indonesia E-commerce Landscape

| Field | Value |
|---|---|
| Document ID | ZOV-03-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Commerce Business Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Evidence labels used: **[FACT]** confirmed by cited source, **[SIGNAL]** observed but unquantified, **[ESTIMATE]** third-party estimate, **[HYPOTHESIS]** untested, **[RECOMMENDATION]** our proposal.

## Channels [SIGNAL]
Major marketplaces observed in public information: Shopee, Tokopedia (combined with TikTok Shop operations), Lazada, Blibli, Bukalapak. Market shares are **not stated** here because no verified primary source was read.

## Payments [FACT]
Midtrans lists bank virtual accounts (IDR 4.000), QRIS (0.7%), e-wallets (GoPay/ShopeePay 2%, DANA/OVO 1.5%), cards (2.9% + IDR 2.000), minimarket (IDR 5.000), paylater (1.7-2%) (SRC-012, accessed 2026-12-02). Indicates customer payment expectations: VA, QRIS and e-wallets are mainstream.

## Regulation (partial, not legal advice)
| Topic | Instrument | Relevance | Status |
|---|---|---|---|
| Electronic-system trade (PMSE) licensing, advertising, supervision; cross-border minimum price; social-commerce rules | Permendag 31/2023 (SRC-014) | Seller obligations; argues against cross-border dropship | PARTIALLY VERIFIED - clauses not reviewed |
| Personal data protection | UU 27/2022 PDP (SRC-015) | Customer data handling, consent, breach notification, data subject rights | PARTIALLY VERIFIED |
| Consumer protection | UU 8/1999 Perlindungan Konsumen | Product information, returns, liability | NOT VERIFIED in this phase |
| Product certification (SNI, BPOM, halal) | Various | Category exclusions in pilot | NOT VERIFIED |
A qualified Indonesian legal review is required before Pilot (GO_LIVE_READINESS).

## Logistics [SIGNAL]
Common couriers (JNE, J&T, SiCepat, AnterAja, Pos Indonesia, plus marketplace logistics). Rates and SLAs not verified.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-012 | [Midtrans - Biaya](https://midtrans.com/id/biaya) | VERIFIED |
| SRC-014 | [JDIH BPK - Permendag No. 31 Tahun 2023 (PMSE)](https://peraturan.bpk.go.id/Details/265202/permendag-no-31-tahun-2023) | PARTIALLY VERIFIED |
| SRC-015 | [JDIH BPK - UU No. 27 Tahun 2022 (Pelindungan Data Pribadi)](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) | PARTIALLY VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md](../14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md)
- [16_SECURITY_GOVERNANCE/DATA_PRIVACY.md](../16_SECURITY_GOVERNANCE/DATA_PRIVACY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Legal review provider (paid?)
- Does ZOVRENA need PMSE-specific licensing beyond NIB for an owned store?
