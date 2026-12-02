# Architecture Principles

| Field | Value |
|---|---|
| Document ID | ZOV-07-005 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

1. **Cloudflare-first, Rp0-first:** use Workers Free, D1, R2 free allowances; no VPS; no paid upgrades without approval.
2. **Python-first:** domain, graphs and API in Python on Python Workers; JS only where the frontend requires it.
3. **Modular monolith:** one deployable Worker with strict module boundaries; split only with evidence (CPU/startup/size limits).
4. **Async-only in Workers:** no threads/process pools; LangGraph via ainvoke/astream (SRC-008).
5. **Ports and adapters** for every external dependency; mock adapters first.
6. **Fail closed** for auth, authorization, stale data, unknown provider state.
7. **Idempotent commands** and append-only audit.
8. **Evidence before adoption:** a package/integration is approved only after the compatibility spike passes (NFR-018).
9. **Manual, owner-approved deployment;** no CI/CD.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md](../02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md)
- [05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
