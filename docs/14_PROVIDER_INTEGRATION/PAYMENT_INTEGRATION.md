# Payment Integration

| Field | Value |
|---|---|
| Document ID | ZOV-14-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | API and Integration Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Status: DISABLED until Pilot approval (legal entity, KYC, owner approval).

## Candidate: Midtrans (fees VERIFIED from official page SRC-012; tax treatment and contract terms NOT VERIFIED)
| Method | Listed fee |
|---|---|
| Bank VA | IDR 4.000 / transaction |
| QRIS | 0.7% |
| GoPay / ShopeePay | 2% |
| DANA / OVO | 1.5% |
| Cards | 2.9% + IDR 2.000 |
| Minimarket | IDR 5.000 |
| Akulaku / Kredivo | 1.7% / 2% |

## Flow
Create payment (server-side, idempotency key = order id) -> customer pays on provider page/instructions -> provider webhook -> verify signature (provider-specific) -> idempotent status update -> audit. Refunds: only via approval (BR-R09).

## Data rule
Never store card data; store provider reference, status, amount, raw event hash only.

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-012 | [Midtrans - Biaya](https://midtrans.com/id/biaya) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](../00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [15_API_CONTRACTS/ORDER_API.md](../15_API_CONTRACTS/ORDER_API.md)
- [04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md](../04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md)

## Related requirements

FR-033

## Open questions

- Which payment provider and which methods for Pilot?
- Seller of record legal entity for KYC?
