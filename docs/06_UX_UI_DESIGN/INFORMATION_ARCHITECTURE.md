# Information Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-06-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Store
```
/                       Homepage (SCR-C01)
/kategori               Category listing (SCR-C02)
/kategori/:slug         Product listing (SCR-C04)
/cari?q=                Search results (SCR-C03)
/produk/:slug           Product detail + gallery (SCR-C05/C06)
/keranjang              Cart (SCR-C07)
/checkout               Checkout (SCR-C08)
/pesanan/:id/pembayaran Payment status (SCR-C09)
/pesanan/:id            Confirmation / tracking (SCR-C10/C11)
/akun                   Account (SCR-C12)
/akun/pesanan           Purchase history (SCR-C13)
/bantuan                Support (SCR-C14)
/pengembalian           Returns & refunds (SCR-C15)
/kebijakan-privasi, /syarat-ketentuan  Legal
```

## Ops (`/ops`)
```
/ops/login, /ops/onboarding, /ops/setup
/ops                     Executive dashboard
/ops/products, /ops/products/:id, /ops/categories
/ops/research, /ops/research/:id
/ops/suppliers, /ops/suppliers/:id, /ops/suppliers/:id/qualification
/ops/pricing/margin
/ops/approvals, /ops/approvals/:id
/ops/agent-runs, /ops/agent-runs/:id
/ops/orders, /ops/fulfillments, /ops/analytics
/ops/admin/providers, /ops/admin/members, /ops/admin/audit, /ops/settings
```
Hosting decision for the ops surface (same domain path vs `ops.zovrena.biz.id` subdomain) is open (DOMAIN_AND_DNS.md).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/SITEMAP.md](SITEMAP.md)
- [09_FRONTEND_ARCHITECTURE/ROUTING_STRATEGY.md](../09_FRONTEND_ARCHITECTURE/ROUTING_STRATEGY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
