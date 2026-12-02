# Accessibility

| Field | Value |
|---|---|
| Document ID | ZOV-06-020 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | UI/UX Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Target: **WCAG 2.2 AA** (NFR-010).

- Semantic HTML landmarks (header, nav, main, footer); one h1 per page.
- Keyboard operable everything; visible focus ring (2 px, contrast >= 3:1).
- Text contrast >= 4.5:1; large text >= 3:1; status not color-only.
- Images: meaningful alt text from product data; decorative images alt=''.
- Forms: programmatic labels, aria-describedby for errors, autocomplete tokens.
- Dynamic updates (cart, payment status, run status) via aria-live polite.
- Target size >= 24x24 CSS px (WCAG 2.2 2.5.8).
- Respect prefers-reduced-motion.
- Language attribute lang='id' on store, lang='en' or 'id' on ops per content.
- Charts have data tables.

Testing: axe-core in E2E, manual keyboard pass, screen reader smoke test (NVDA/TalkBack) per release.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [18_TESTING_QUALITY/UI_UX_TESTING.md](../18_TESTING_QUALITY/UI_UX_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
