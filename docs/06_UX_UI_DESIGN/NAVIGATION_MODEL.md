# Navigation Model

| Field | Value |
|---|---|
| Document ID | ZOV-06-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Store
Mobile: top bar (logo, search, cart badge) + bottom nav (Beranda, Kategori, Keranjang, Akun). Desktop: header with category menu. Breadcrumbs on listing/PDP. Footer: policies, support, business identity.

## Ops
Left sidebar grouped by job: **Overview** (Dashboard, Approvals [badge]), **Catalog** (Products, Categories), **Sourcing** (Research, Suppliers, Margin), **Agents** (Runs), **Orders** (Orders, Fulfillment), **Insight** (Analytics), **Admin** (Providers, Members, Audit, Settings). Items hidden when the role lacks permission (UI convenience only; server enforces). Global command palette (Ctrl/Cmd+K) for search by ID.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md](INFORMATION_ARCHITECTURE.md)
- [16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md](../16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
