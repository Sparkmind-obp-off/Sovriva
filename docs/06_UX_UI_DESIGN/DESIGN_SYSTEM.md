# Design System

| Field | Value |
|---|---|
| Document ID | ZOV-06-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Design System Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

## Structure
Tokens (color, type, spacing, radius, shadow, motion) -> primitives (Button, Input, Badge...) -> patterns (DataTable, DecisionForm, AiDraftPanel) -> screens. Tokens are CSS custom properties so they work with any frontend approach chosen in 09_FRONTEND_ARCHITECTURE.

## Theming
`data-surface="store"` and `data-surface="ops"` switch density and some tokens (ops uses compact spacing scale).

## Governance
New components require: purpose, states (default/hover/focus/active/disabled/loading/error), a11y notes, usage do/don't.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/COLOR_TOKENS.md](COLOR_TOKENS.md)
- [06_UX_UI_DESIGN/COMPONENT_LIBRARY.md](COMPONENT_LIBRARY.md)
- [06_UX_UI_DESIGN/SPACING_AND_LAYOUT.md](SPACING_AND_LAYOUT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
