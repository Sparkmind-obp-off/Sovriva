# Purchase Journey (detailed)

| Field | Value |
|---|---|
| Document ID | ZOV-04-009 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Customer Experience Strategist |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
sequenceDiagram
  actor C as Customer
  participant S as Storefront
  participant API as Worker API
  participant PG as Payment provider (disabled until approved)
  C->>S: Add variant to cart
  S->>API: PUT /storefront/cart/items/{variant_id}
  API-->>S: cart with fresh price/stock
  C->>S: Checkout (address, contact)
  S->>API: POST /storefront/checkout (Idempotency-Key)
  API->>API: revalidate price, stock freshness, compute shipping
  API-->>S: 201 order pending_payment
  alt provider enabled (owner-approved)
    S->>PG: redirect / show VA or QRIS
    PG-->>API: webhook (signed)
    API->>API: verify signature, idempotent update
    API-->>S: status paid
  else mock mode
    S-->>C: "Pembayaran belum aktif" notice
  end
```
Key rules: price is re-validated at checkout; order never marked paid by client call; webhook is the only path to `paid`.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [15_API_CONTRACTS/ORDER_API.md](../15_API_CONTRACTS/ORDER_API.md)
- [14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md](../14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md)

## Related requirements

FR-031, FR-032, FR-033

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
