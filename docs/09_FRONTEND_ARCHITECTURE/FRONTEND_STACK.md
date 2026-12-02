# Frontend Stack Evaluation

| Field | Value |
|---|---|
| Document ID | ZOV-09-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Option | Compatibility (CF) | Maintainability | SEO (store) | DX | A11y | Cost | Verdict |
|---|---|---|---|---|---|---|---|
| A. Server-rendered HTML from the Python Worker (Jinja2-like templates) + htmx/Alpine for interactivity | Good if template lib is pure-Python (Jinja2 is pure Python - verify in spike) | High (one language) | Excellent | Good | Good (semantic HTML) | Rp0 | **Recommended for Store** |
| B. Static SPA (Vite + React/Preact) served as Workers static assets, calling the API | Excellent | Medium (second language/toolchain) | Weak without SSR | Excellent | Depends | Rp0 | **Recommended for Ops** (Clerk React SDK, rich tables) |
| C. Full-stack JS framework (Next.js/Nuxt via OpenNext) | Possible but heavy; build must be Linux | Low for Python-first team | Good | Good | Good | Rp0 but complex | Rejected (conflicts Python-first, deploy complexity) |
| D. Hono (TypeScript) Pages app as BFF + Python Worker API | Excellent (platform default) | Medium | Good (SSR JSX) | Good | Good | Rp0 | Viable alternative for Store if A fails spike |

Recommendation (proposal, ADR needed when frontend implementation is authorized): Store = Option A (fallback D); Ops = Option B. Both deployed to the owner's Cloudflare account.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [09_FRONTEND_ARCHITECTURE/APPLICATION_STRUCTURE.md](APPLICATION_STRUCTURE.md)
- [07_SYSTEM_ARCHITECTURE/TECH_STACK.md](../07_SYSTEM_ARCHITECTURE/TECH_STACK.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- Approve split frontend approach (A for Store, B for Ops)?
