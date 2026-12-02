# Module Structure (proposed)

| Field | Value |
|---|---|
| Document ID | ZOV-08-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Principal Python Engineer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```
src/
  entry.py                    # existing WorkerEntrypoint; becomes thin router
  zovrena/
    __init__.py               # existing
    http/                     # router, request/response helpers, error mapping
    security/auth.py          # existing fail-closed boundary
    security/clerk_verifier.py# proposed concrete verifier (after spike)
    security/authz.py         # permission matrix
    identity/   catalog/   research/   suppliers/
    pricing/ (margin.py moves from commerce/ or re-exports)
    orders/   customers/   fulfillment/   support/
    approvals/   audit/   analytics/
    agents/
      product_research.py     # existing deterministic mock
      graphs/wf01_research.py # proposed LangGraph StateGraph
      nodes/                  # node functions
      state.py                # TypedDict/Pydantic state schemas
    providers/contracts.py, registry.py   # existing
    providers/mock/           # deterministic fixtures
    providers/live/           # disabled adapters
    infra/d1.py, r2.py, idempotency.py
migrations/0001_commerce_core.sql (existing), 0002_... (proposed)
tests/ (existing 3 files) + per-module tests
```
Each module: `domain.py` (pure), `service.py` (use cases), `repository.py` (SQL), `api.py` (handlers), `schemas.py` (request/response validation).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md](../23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
