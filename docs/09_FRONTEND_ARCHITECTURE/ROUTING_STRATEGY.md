# Routing Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-09-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Store routes are server routes in the Worker (06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md). Ops is a client-routed SPA under `/ops/*` with history fallback to `/ops/index.html`; API data paths (`/api/v1/*`) are protected server-side regardless of client routing. Deep links preserve filters in query strings.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md](../06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
