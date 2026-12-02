# Entity Relationship Model

| Field | Value |
|---|---|
| Document ID | ZOV-10-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

```mermaid
erDiagram
  WORKSPACES ||--o{ WORKSPACE_MEMBERS : has
  WORKSPACES ||--o{ CATEGORIES : has
  CATEGORIES ||--o{ CATEGORIES : parent
  CATEGORIES ||--o{ PRODUCTS : classifies
  PRODUCTS ||--o{ PRODUCT_VARIANTS : has
  PRODUCTS ||--o{ PRODUCT_MEDIA : has
  PRODUCTS ||--o{ SUPPLIER_OFFERS : sourced_by
  SUPPLIERS ||--o{ SUPPLIER_OFFERS : offers
  SUPPLIERS ||--o{ SUPPLIER_QUALIFICATIONS : assessed_by
  SUPPLIER_OFFERS ||--o{ COST_COMPONENTS : has
  PRODUCT_VARIANTS ||--o{ PRICES : priced
  CUSTOMERS ||--o{ CUSTOMER_ADDRESSES : has
  CUSTOMERS ||--o{ ORDERS : places
  ORDERS ||--o{ ORDER_ITEMS : contains
  ORDER_ITEMS }o--|| PRODUCT_VARIANTS : of
  ORDERS ||--o{ PAYMENT_REFERENCES : paid_by
  ORDERS ||--o{ FULFILLMENTS : fulfilled_by
  ORDERS ||--o{ SUPPORT_TICKETS : about
  ORDERS ||--o{ RETURN_REQUESTS : returned
  PRODUCT_RESEARCH ||--o{ RESEARCH_EVIDENCE : supported_by
  AGENT_RUNS ||--o| PRODUCT_RESEARCH : produces
  APPROVAL_REQUESTS }o--|| WORKSPACES : in
  PROVIDER_POLICIES ||--o{ PROVIDER_USAGE : meters
  AUDIT_EVENTS }o--|| WORKSPACES : in
```
All workspace-scoped tables carry `workspace_id` and use composite foreign keys `(workspace_id, id)` as the existing migration does (VERIFIED in 0001 for products/offers/categories/suppliers).

## Entity catalogue
| Entity | Table | Module (owner) | Data class | Key fields | Relationships | In migration 0001? |
|---|---|---|---|---|---|---|
| User | users (proposed) / workspace_members.clerk_user_id (existing) | identity | Transactional (identity reference) | clerk_user_id PK, email_hash, display_name, status, created_at | 1..* WorkspaceMember | PARTIAL - only clerk_user_id inside workspace_members |
| Workspace | workspaces | identity | Transactional (tenant) | id, name, slug, status, settings_json (proposed), created_at, updated_at | 1..* every workspace-scoped entity | YES |
| Role | workspace_members.role (existing CHECK) | identity | Configuration | owner \| admin \| operator \| analyst \| customer | assigned per WorkspaceMember | YES (as enum) |
| Permission | role_permissions (proposed, or code constant) | identity | Configuration | role, permission_key (e.g. product.write) | N..N Role | NO |
| Customer | customers (proposed) | customers | Transactional (personal data) | id, workspace_id, clerk_user_id nullable, name, phone_enc, email_enc, consent_at, deleted_at | 1..* Order, Address | NO |
| Address | customer_addresses (proposed) | customers | Transactional (personal data) | id, customer_id, recipient, phone_enc, line1_enc, district, city, province, postal_code | N..1 Customer | NO |
| Category | categories | catalog | Transactional | id, workspace_id, parent_id, name, slug, status | self parent; 1..* Product | YES |
| Product | products | catalog | Transactional | id, workspace_id, category_id, title, slug, description, currency, status, evidence_json, approved_by, approved_at | N..1 Category; 1..* ProductVariant, SupplierProduct | YES |
| ProductVariant | product_variants (proposed) | catalog | Transactional | id, workspace_id, product_id, sku, option_values_json, weight_grams, status | N..1 Product; 1..* Price, OrderItem | NO |
| ProductMedia | product_media (proposed) + R2 objects | catalog | Transactional + object | id, workspace_id, product_id, r2_key, mime, bytes, width, height, alt_text, position | N..1 Product | NO |
| Supplier | suppliers | suppliers | Transactional | id, workspace_id, name, country_code, contact_email, website_url, fulfillment_model, status, terms_reviewed_at | 1..* SupplierProduct, SupplierQualification | YES |
| SupplierQualification | supplier_qualifications (proposed) | suppliers | Transactional | id, workspace_id, supplier_id, checklist_json, score, status, decided_by | N..1 Supplier; 0..1 Approval | NO |
| SupplierProduct | supplier_offers | suppliers | Transactional (snapshot) | id, workspace_id, product_id, supplier_id, supplier_sku, supplier_cost_minor, shipping_cost_minor, currency, stock_quantity, lead_time_days, source_url, status, checked_at | N..1 Product, Supplier | YES |
| Price | prices (proposed) | pricing | Transactional (versioned) | id, workspace_id, variant_id, amount_minor, currency, valid_from, valid_to, approval_id | N..1 ProductVariant | NO |
| Cost | cost_components (proposed) | pricing | Transactional | id, workspace_id, offer_id, kind (supplier\|shipping\|platform_fee\|payment_fee\|packaging\|other), amount_minor or rate_bps | N..1 SupplierProduct | PARTIAL - supplier/shipping cost columns on supplier_offers |
| InventorySnapshot | inventory_snapshots (proposed) / supplier_offers.stock_quantity | suppliers | Snapshot | id, workspace_id, offer_id, quantity, observed_at, source | N..1 SupplierProduct | PARTIAL |
| Cart | carts, cart_items (proposed) | orders | Ephemeral transactional | id, workspace_id, customer_id nullable, session_hash, expires_at; items: variant_id, qty, unit_price_minor_snapshot | 0..1 Customer | NO |
| Order | orders (proposed) | orders | Transactional (financial) | id, workspace_id, customer_id, order_number, status, subtotal_minor, shipping_minor, total_minor, currency, idempotency_key, created_at | 1..* OrderItem; 0..* PaymentReference, Fulfillment | NO |
| OrderItem | order_items (proposed) | orders | Transactional (financial) | id, order_id, variant_id, supplier_offer_id, qty, unit_price_minor, unit_cost_minor_snapshot | N..1 Order | NO |
| PaymentReference | payment_references (proposed) | orders | Transactional (financial reference only) | id, workspace_id, order_id, provider_id, provider_ref, status, amount_minor, raw_event_hash, updated_at | N..1 Order | NO |
| Fulfillment | fulfillments (proposed) | fulfillment | Transactional | id, workspace_id, order_id, supplier_id, courier, tracking_number, status, eta, exception_code | N..1 Order, Supplier | NO |
| SupportTicket | support_tickets (proposed) | support | Transactional (personal data) | id, workspace_id, customer_id nullable, order_id nullable, subject, status, channel | N..1 Customer/Order | NO |
| ReturnRequest | return_requests (proposed) | support | Transactional (financial impact) | id, workspace_id, order_id, reason_code, status, approval_id | N..1 Order; 0..1 Approval | NO |
| ProductResearch | product_research (proposed) | research | Research | id, workspace_id, run_id, query_json, score, score_breakdown_json, recommendation, status | 1..* ResearchEvidence; 1 AgentRun | NO |
| ResearchEvidence | research_evidence (proposed) | research | Research | id, workspace_id, research_id, provider_id, source_url, retrieved_at, evidence_type, excerpt, excerpt_sha256, confidence, accepted | N..1 ProductResearch | NO (products.evidence_json exists) |
| AgentRun | agent_runs (proposed) | agents | Agent execution | id, workspace_id, workflow_id, thread_id, status, started_by, budget_json, usage_json, error_code, correlation_id, started_at, ended_at | 1..* AgentState (checkpoints) | NO |
| AgentState | LangGraph checkpoint tables (WorkerCloudflareD1Saver) in separate D1 DB | agents | Agent execution (opaque) | thread_id, checkpoint_ns, checkpoint_id, blob | N..1 AgentRun via thread_id | NO |
| Approval | approval_requests | approvals | Governance | id, workspace_id, resource_type, resource_id, action, requested_by, status, decided_by, decision_note, decided_at | polymorphic resource | YES (resource_type enum must be extended) |
| Provider | provider_policies (proposed) / code registry (existing) | providers | Configuration | provider_id, capability, enabled, mode, timeout_seconds, max_retries, daily_request_limit, cost_class | 1..* ProviderUsage | PARTIAL - Python registry only |
| ProviderUsage | provider_usage (proposed) | providers | Operational metering | id, workspace_id, provider_id, run_id, calls, units, est_cost_minor, day | N..1 Provider | NO |
| AuditEvent | audit_events | audit | Audit (append-only) | id, workspace_id, actor_id, action, resource_type, resource_id, correlation_id, details_json, created_at | references any | YES |
| AnalyticsEvent | analytics_events (proposed) | analytics | Analytics | id, workspace_id, event_name, anonymous_id_hash, customer_id nullable, properties_json, occurred_at | - | NO |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)
- [10_DATA_ARCHITECTURE/DATA_DICTIONARY.md](DATA_DICTIONARY.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
