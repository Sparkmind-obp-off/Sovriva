# Component Library

| Field | Value |
|---|---|
| Document ID | ZOV-06-014 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Design System Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Component | Surface | Variants/States | Notes |
|---|---|---|---|
| Button | both | primary, secondary, ghost, destructive; loading, disabled | Destructive requires confirm |
| Input / MoneyInput | both | default, error, disabled | MoneyInput formats IDR, stores integer |
| Select / RadioGroup / Checkbox / Toggle | both | - | Native elements preferred |
| ProductCard | store | default, out-of-stock, stale | Single link target |
| Gallery / GalleryModal | store | - | Focus trap |
| VariantSelector | store | available, unavailable | Radio semantics |
| PriceTag | both | normal, changed | Shows old price only for real changes |
| StockState / FreshnessBadge | both | fresh, stale, unknown | Text + icon |
| StatusBadge | both | per state machine | Consistent wording |
| DataTable | ops | sortable, selectable, empty, loading | Server pagination |
| FilterBar | ops | - | URL-synced filters |
| DecisionForm | ops | approve, reject, request changes | Note mandatory |
| DiffView | ops | - | Old vs new values |
| AiDraftPanel | ops | draft, edited, accepted | Label 'Draf AI', sources list |
| EvidenceItem | ops | accepted, rejected | Provider, URL, retrieved_at, confidence |
| Timeline | both | - | Ordered list |
| JsonViewer | ops | - | Redacted values shown as *** |
| ConfirmDialog | both | standard, typed confirmation | Focus management |
| Toast / Notice / Banner | both | info, success, warning, error | aria-live |
| EnvBadge | ops | DEV, STAGING, PROD | Always visible |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/DESIGN_SYSTEM.md](DESIGN_SYSTEM.md)
- [09_FRONTEND_ARCHITECTURE/COMPONENT_ARCHITECTURE.md](../09_FRONTEND_ARCHITECTURE/COMPONENT_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
