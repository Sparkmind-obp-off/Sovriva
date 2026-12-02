# Form Design

| Field | Value |
|---|---|
| Document ID | ZOV-06-016 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Labels above fields; required fields marked with text '(wajib)' not only an asterisk.
- Validate on blur and on submit; server errors mapped to fields via `errors[].field`.
- Address fields: province -> city/regency -> district -> postal code; free-text line for street.
- Phone: Indonesian format guidance '08xx / +62'; normalize server-side to E.164.
- Money inputs: 'Rp' prefix, thousand separators while typing, stored as integer.
- Long forms (qualification) autosave drafts every 10 s to local storage; server save explicit.
- Never clear user input on error.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [09_FRONTEND_ARCHITECTURE/FORM_AND_VALIDATION.md](../09_FRONTEND_ARCHITECTURE/FORM_AND_VALIDATION.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
