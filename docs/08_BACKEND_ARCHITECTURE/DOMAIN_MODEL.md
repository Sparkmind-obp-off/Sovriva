# Domain Model

| Field | Value |
|---|---|
| Document ID | ZOV-08-003 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
classDiagram
  class Workspace
  class Product {status: ProductStatus; transition(to, actor)}
  class ProductVariant
  class Supplier {status}
  class SupplierOffer {is_stale(now, window)}
  class MarginBreakdown {contribution; margin_percent}
  class ProductResearch {score; recommendation}
  class Evidence {provider; source_url; retrieved_at}
  class Approval {decide(actor, decision, note)}
  class Order {status: OrderStatus}
  class AgentRun {status; budget; usage}
  Workspace "1" --> "*" Product
  Product "1" --> "*" ProductVariant
  Product "1" --> "*" SupplierOffer
  Supplier "1" --> "*" SupplierOffer
  ProductResearch "1" --> "*" Evidence
  ProductResearch --> AgentRun
  Approval ..> Product
  Order "1" --> "*" ProductVariant
```

## Value objects
Money(amount_minor:int, currency), Percentage(bps:int), Slug, WorkspaceId, CorrelationId, IdempotencyKey.

## State machines
Product (02_PRODUCT_STRATEGY/PRODUCT_LIFECYCLE.md), Supplier (draft -> under_review -> approved/rejected -> paused), Approval (pending -> approved/rejected/cancelled), Order (pending_payment -> paid -> processing -> shipped -> delivered -> completed; cancelled, refunded), AgentRun (queued -> running -> waiting_approval -> completed / failed / cancelled / halted_budget).

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](../10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md)
- [08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md](BUSINESS_LOGIC.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
