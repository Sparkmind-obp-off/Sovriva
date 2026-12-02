# Interaction Patterns

| Field | Value |
|---|---|
| Document ID | ZOV-06-015 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- **Optimistic UI only for reversible, low-risk actions** (e.g. cart quantity). Never for approvals, prices, orders.
- **Confirm-with-consequence** dialogs for sensitive actions: show impact (price diff, margin, affected orders).
- **Typed confirmation** for kill switch and destructive admin actions.
- **Idempotent submit**: buttons disable on submit; client generates Idempotency-Key per form instance.
- **Polling with backoff** for agent run and payment status (2s, 4s, 8s, max 30s); stop when terminal.
- **Undo** only where the backend supports reversal (e.g. pause product), otherwise none.
- **Keyboard shortcuts** in ops: `/` search, `g a` approvals, `j/k` table navigation.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/FORM_DESIGN.md](FORM_DESIGN.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
