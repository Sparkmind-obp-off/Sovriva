# Performance Strategy

| Field | Value |
|---|---|
| Document ID | ZOV-09-012 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

- Store LCP < 2.5 s, CLS < 0.1, INP < 200 ms on mid-range mobile (targets).
- Images: responsive sizes, WebP, lazy loading below the fold; R2 + edge cache.
- HTML cached at edge for anonymous catalog pages with short TTL and purge on product/price change.
- JS budget store < 50 KB gzipped; ops SPA code-split per feature.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [06_UX_UI_DESIGN/RESPONSIVE_DESIGN.md](../06_UX_UI_DESIGN/RESPONSIVE_DESIGN.md)
- [18_TESTING_QUALITY/PERFORMANCE_TESTING.md](../18_TESTING_QUALITY/PERFORMANCE_TESTING.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
