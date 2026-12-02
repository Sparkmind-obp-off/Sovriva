# Technical Roadmap

| Field | Value |
|---|---|
| Document ID | ZOV-21-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Technology Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Step | Work | Exit criteria |
|---|---|---|
| T1 Spike | pywrangler dev of existing entry; LangGraph ainvoke; D1 saver; interrupt/resume; Clerk verifier via Web Crypto; CPU/startup/bundle measurement | Spike report; ADR-005/007 updated |
| T2 Foundation | Router, error model, correlation id, auth middleware, authz matrix, idempotency, audit writer, migration 0002 | Foundation tests pass |
| T3 Catalog & suppliers | Modules + APIs + Ops screens | FR-005/006/011/013 ACs |
| T4 Research & approvals | WF-01 graph (mock), approval API, run monitor | FR-008..010, 016, 018-020 ACs |
| T5 Pricing & providers | Margin API, price change, provider registry API, kill switch, budgets | FR-014/015/021/040 ACs |
| T6 Storefront read | Store templates, media, search, cart | MVP-2 ACs |
| T7 Transactions | Checkout, payment sandbox, orders, fulfillment, support, returns | Pilot ACs |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md](../23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
