# UX Flows (detailed)

| Field | Value |
|---|---|
| Document ID | ZOV-06-006 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Senior Product Designer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## UF-02 Research to approval
```mermaid
flowchart TD
  A[O08: New research request form] -->|submit, Idempotency-Key| B[Run created - status running]
  B --> C[O15: Run list shows progress]
  C --> D{Run outcome}
  D -->|waiting_approval| E[O09: Opportunity detail - score, breakdown, evidence, margin]
  D -->|halted_budget / failed| F[O16: Run detail - error, retry guidance]
  E -->|Send for approval| G[O17: Queue item]
  G --> H{Owner decision}
  H -->|approve + note| I[Run resumes -> product approved -> toast + audit]
  H -->|reject + note| J[Product rejected]
  H -->|request more evidence| K[New run linked to same research]
```

## UF-07 Customer purchase (mobile)
```mermaid
flowchart LR
  P[PDP: select variant] --> Q{Offer fresh?}
  Q -->|no| R[Add-to-cart disabled + 'sedang dikonfirmasi']
  Q -->|yes| S[Add to cart -> bottom sheet 'Lihat keranjang']
  S --> T[Cart: qty, total incl. est. shipping]
  T --> U[Checkout: contact, address, shipping option]
  U --> V[Review total -> Place order]
  V --> W{Payment provider enabled?}
  W -->|yes| X[Payment page/instructions] --> Y[Status polling + webhook]
  W -->|no| Z[Clear notice: pembayaran belum aktif]
```

## UF-04 Price change
Margin calculator -> 'Ajukan perubahan harga' -> confirmation dialog shows old price, new price, contribution old/new, margin floor check -> creates approval -> owner sees diff in queue -> approve -> price applied with valid_from timestamp.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/USER_FLOW_CATALOG.md](USER_FLOW_CATALOG.md)
- [12_LANGGRAPH/INTERRUPT_AND_RESUME.md](../12_LANGGRAPH/INTERRUPT_AND_RESUME.md)

## Related requirements

FR-008, FR-015, FR-016, FR-030, FR-032

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
