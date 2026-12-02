# Component Architecture

| Field | Value |
|---|---|
| Document ID | ZOV-09-008 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Primitives implement 06_UX_UI_DESIGN/COMPONENT_LIBRARY.md with CSS custom-property tokens shared by both surfaces. Feature components compose primitives and own data fetching. Store components render server-side (templates/macros) with progressive enhancement; ops components are client-side.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/COMPONENT_LIBRARY.md](../06_UX_UI_DESIGN/COMPONENT_LIBRARY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
