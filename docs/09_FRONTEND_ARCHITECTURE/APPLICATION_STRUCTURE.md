# Application Structure (proposed)

| Field | Value |
|---|---|
| Document ID | ZOV-09-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Frontend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```
web/
  store/                 # Option A: templates rendered by Worker
    templates/ (base.html, home.html, category.html, product.html, cart.html, checkout.html, ...)
    static/ (css tokens, htmx.min.js, store.js)
  ops/                   # Option B: Vite SPA
    src/
      app/ (router, providers: ClerkProvider, QueryClient)
      features/ (catalog, research, suppliers, pricing, approvals, agent-runs, orders, fulfillment, analytics, admin)
      components/ (design-system primitives)
      lib/ (apiClient, idempotency, formatters)
    index.html
```

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [09_FRONTEND_ARCHITECTURE/COMPONENT_ARCHITECTURE.md](COMPONENT_ARCHITECTURE.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
