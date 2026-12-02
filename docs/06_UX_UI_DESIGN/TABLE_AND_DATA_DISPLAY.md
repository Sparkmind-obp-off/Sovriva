# Table and Data Display

| Field | Value |
|---|---|
| Document ID | ZOV-06-017 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Server-side pagination (cursor), default 25 rows, URL-synced filters/sort.
- Numbers right-aligned with tabular numerals; money as 'Rp1.250.000'.
- Dates: relative ('3 jam lalu') with absolute tooltip in Asia/Jakarta.
- IDs truncated with copy button; full ID in monospace on hover/focus.
- Status columns use StatusBadge with text.
- Charts always paired with a data table toggle.
- PII columns (phone, address) masked by default; reveal requires permission and is audited.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/COMPONENT_LIBRARY.md](COMPONENT_LIBRARY.md)
- [16_SECURITY_GOVERNANCE/DATA_PRIVACY.md](../16_SECURITY_GOVERNANCE/DATA_PRIVACY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
