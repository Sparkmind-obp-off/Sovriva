# Service (Module) Boundaries

| Field | Value |
|---|---|
| Document ID | ZOV-08-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Backend Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

| Module | Responsibility | Owns entities | Existing code |
|---|---|---|---|
| identity | Users, workspaces, memberships, roles, permissions | Workspace, User, Role, Permission | security/auth.py (existing) |
| catalog | Categories, products, variants, media, lifecycle | Category, Product, ProductVariant, ProductMedia | - |
| research | Research requests, evidence, scoring records | ProductResearch, ResearchEvidence | agents/product_research.py (mock, existing) |
| suppliers | Suppliers, qualifications, offers, inventory snapshots | Supplier, SupplierQualification, SupplierProduct, InventorySnapshot | - |
| pricing | Margin calculation, prices, cost components, price changes | Price, Cost | commerce/margin.py (existing) |
| orders | Carts, checkout, orders, payment references | Cart, Order, OrderItem, PaymentReference | - |
| customers | Customer profiles, addresses, consent, deletion | Customer, Address | - |
| fulfillment | Supplier handoff, tracking, exceptions | Fulfillment | - |
| support | Tickets, return requests | SupportTicket, ReturnRequest | - |
| agents | LangGraph graphs, nodes, runs, budgets | AgentRun, AgentState | - |
| approvals | Approval requests, decisions, policy | Approval | - |
| providers | Provider registry, adapters, usage metering | Provider, ProviderUsage | providers/contracts.py, registry.py (existing) |
| analytics | Events, KPI aggregation | AnalyticsEvent | - |
| audit | Append-only audit events | AuditEvent | - |

Rules: modules call each other only through service interfaces; no cross-module SQL joins in writes (reads for dashboards may use read-only queries in analytics). Approvals and audit are cross-cutting services used by all.

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/ENTITY_RELATIONSHIP_MODEL.md](../10_DATA_ARCHITECTURE/ENTITY_RELATIONSHIP_MODEL.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
