# Data Dictionary

| Field | Value |
|---|---|
| Document ID | ZOV-10-004 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Database Architect |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Conventions: ids are TEXT (ULID proposed for sortable ids), timestamps ISO-8601 UTC text (as in 0001), money `*_minor` INTEGER, JSON columns validated with json_valid, `_enc` suffix = application-level encrypted.

| Entity | Table | Field | Definition / notes | Data class |
|---|---|---|---|---|
| User | users | clerk_user_id | clerk_user_id PK | Transactional (identity reference) |
| User | users | email_hash | email_hash | Transactional (identity reference) |
| User | users | display_name | display_name | Transactional (identity reference) |
| User | users | status | status | Transactional (identity reference) |
| User | users | created_at | created_at | Transactional (identity reference) |
| Workspace | workspaces | id | id | Transactional (tenant) |
| Workspace | workspaces | name | name | Transactional (tenant) |
| Workspace | workspaces | slug | slug | Transactional (tenant) |
| Workspace | workspaces | status | status | Transactional (tenant) |
| Workspace | workspaces | settings_json | settings_json (proposed) | Transactional (tenant) |
| Workspace | workspaces | created_at | created_at | Transactional (tenant) |
| Workspace | workspaces | updated_at | updated_at | Transactional (tenant) |
| Role | workspace_members.role | owner | owner \| admin \| operator \| analyst \| customer | Configuration |
| Permission | role_permissions | role | role | Configuration |
| Permission | role_permissions | permission_key | permission_key (e.g. product.write) | Configuration |
| Customer | customers | id | id | Transactional (personal data) |
| Customer | customers | workspace_id | workspace_id | Transactional (personal data) |
| Customer | customers | clerk_user_id | clerk_user_id nullable | Transactional (personal data) |
| Customer | customers | name | name | Transactional (personal data) |
| Customer | customers | phone_enc | phone_enc | Transactional (personal data) |
| Customer | customers | email_enc | email_enc | Transactional (personal data) |
| Customer | customers | consent_at | consent_at | Transactional (personal data) |
| Customer | customers | deleted_at | deleted_at | Transactional (personal data) |
| Address | customer_addresses | id | id | Transactional (personal data) |
| Address | customer_addresses | customer_id | customer_id | Transactional (personal data) |
| Address | customer_addresses | recipient | recipient | Transactional (personal data) |
| Address | customer_addresses | phone_enc | phone_enc | Transactional (personal data) |
| Address | customer_addresses | line1_enc | line1_enc | Transactional (personal data) |
| Address | customer_addresses | district | district | Transactional (personal data) |
| Address | customer_addresses | city | city | Transactional (personal data) |
| Address | customer_addresses | province | province | Transactional (personal data) |
| Address | customer_addresses | postal_code | postal_code | Transactional (personal data) |
| Category | categories | id | id | Transactional |
| Category | categories | workspace_id | workspace_id | Transactional |
| Category | categories | parent_id | parent_id | Transactional |
| Category | categories | name | name | Transactional |
| Category | categories | slug | slug | Transactional |
| Category | categories | status | status | Transactional |
| Product | products | id | id | Transactional |
| Product | products | workspace_id | workspace_id | Transactional |
| Product | products | category_id | category_id | Transactional |
| Product | products | title | title | Transactional |
| Product | products | slug | slug | Transactional |
| Product | products | description | description | Transactional |
| Product | products | currency | currency | Transactional |
| Product | products | status | status | Transactional |
| Product | products | evidence_json | evidence_json | Transactional |
| Product | products | approved_by | approved_by | Transactional |
| Product | products | approved_at | approved_at | Transactional |
| ProductVariant | product_variants | id | id | Transactional |
| ProductVariant | product_variants | workspace_id | workspace_id | Transactional |
| ProductVariant | product_variants | product_id | product_id | Transactional |
| ProductVariant | product_variants | sku | sku | Transactional |
| ProductVariant | product_variants | option_values_json | option_values_json | Transactional |
| ProductVariant | product_variants | weight_grams | weight_grams | Transactional |
| ProductVariant | product_variants | status | status | Transactional |
| ProductMedia | product_media | id | id | Transactional + object |
| ProductMedia | product_media | workspace_id | workspace_id | Transactional + object |
| ProductMedia | product_media | product_id | product_id | Transactional + object |
| ProductMedia | product_media | r2_key | r2_key | Transactional + object |
| ProductMedia | product_media | mime | mime | Transactional + object |
| ProductMedia | product_media | bytes | bytes | Transactional + object |
| ProductMedia | product_media | width | width | Transactional + object |
| ProductMedia | product_media | height | height | Transactional + object |
| ProductMedia | product_media | alt_text | alt_text | Transactional + object |
| ProductMedia | product_media | position | position | Transactional + object |
| Supplier | suppliers | id | id | Transactional |
| Supplier | suppliers | workspace_id | workspace_id | Transactional |
| Supplier | suppliers | name | name | Transactional |
| Supplier | suppliers | country_code | country_code | Transactional |
| Supplier | suppliers | contact_email | contact_email | Transactional |
| Supplier | suppliers | website_url | website_url | Transactional |
| Supplier | suppliers | fulfillment_model | fulfillment_model | Transactional |
| Supplier | suppliers | status | status | Transactional |
| Supplier | suppliers | terms_reviewed_at | terms_reviewed_at | Transactional |
| SupplierQualification | supplier_qualifications | id | id | Transactional |
| SupplierQualification | supplier_qualifications | workspace_id | workspace_id | Transactional |
| SupplierQualification | supplier_qualifications | supplier_id | supplier_id | Transactional |
| SupplierQualification | supplier_qualifications | checklist_json | checklist_json | Transactional |
| SupplierQualification | supplier_qualifications | score | score | Transactional |
| SupplierQualification | supplier_qualifications | status | status | Transactional |
| SupplierQualification | supplier_qualifications | decided_by | decided_by | Transactional |
| SupplierProduct | supplier_offers | id | id | Transactional (snapshot) |
| SupplierProduct | supplier_offers | workspace_id | workspace_id | Transactional (snapshot) |
| SupplierProduct | supplier_offers | product_id | product_id | Transactional (snapshot) |
| SupplierProduct | supplier_offers | supplier_id | supplier_id | Transactional (snapshot) |
| SupplierProduct | supplier_offers | supplier_sku | supplier_sku | Transactional (snapshot) |
| SupplierProduct | supplier_offers | supplier_cost_minor | supplier_cost_minor | Transactional (snapshot) |
| SupplierProduct | supplier_offers | shipping_cost_minor | shipping_cost_minor | Transactional (snapshot) |
| SupplierProduct | supplier_offers | currency | currency | Transactional (snapshot) |
| SupplierProduct | supplier_offers | stock_quantity | stock_quantity | Transactional (snapshot) |
| SupplierProduct | supplier_offers | lead_time_days | lead_time_days | Transactional (snapshot) |
| SupplierProduct | supplier_offers | source_url | source_url | Transactional (snapshot) |
| SupplierProduct | supplier_offers | status | status | Transactional (snapshot) |
| SupplierProduct | supplier_offers | checked_at | checked_at | Transactional (snapshot) |
| Price | prices | id | id | Transactional (versioned) |
| Price | prices | workspace_id | workspace_id | Transactional (versioned) |
| Price | prices | variant_id | variant_id | Transactional (versioned) |
| Price | prices | amount_minor | amount_minor | Transactional (versioned) |
| Price | prices | currency | currency | Transactional (versioned) |
| Price | prices | valid_from | valid_from | Transactional (versioned) |
| Price | prices | valid_to | valid_to | Transactional (versioned) |
| Price | prices | approval_id | approval_id | Transactional (versioned) |
| Cost | cost_components | id | id | Transactional |
| Cost | cost_components | workspace_id | workspace_id | Transactional |
| Cost | cost_components | offer_id | offer_id | Transactional |
| Cost | cost_components | kind | kind (supplier\|shipping\|platform_fee\|payment_fee\|packaging\|other) | Transactional |
| Cost | cost_components | amount_minor | amount_minor or rate_bps | Transactional |
| InventorySnapshot | inventory_snapshots | id | id | Snapshot |
| InventorySnapshot | inventory_snapshots | workspace_id | workspace_id | Snapshot |
| InventorySnapshot | inventory_snapshots | offer_id | offer_id | Snapshot |
| InventorySnapshot | inventory_snapshots | quantity | quantity | Snapshot |
| InventorySnapshot | inventory_snapshots | observed_at | observed_at | Snapshot |
| InventorySnapshot | inventory_snapshots | source | source | Snapshot |
| Cart | carts, | id | id | Ephemeral transactional |
| Cart | carts, | workspace_id | workspace_id | Ephemeral transactional |
| Cart | carts, | customer_id | customer_id nullable | Ephemeral transactional |
| Cart | carts, | session_hash | session_hash | Ephemeral transactional |
| Cart | carts, | expires_at; | expires_at; items: variant_id | Ephemeral transactional |
| Cart | carts, | qty | qty | Ephemeral transactional |
| Cart | carts, | unit_price_minor_snapshot | unit_price_minor_snapshot | Ephemeral transactional |
| Order | orders | id | id | Transactional (financial) |
| Order | orders | workspace_id | workspace_id | Transactional (financial) |
| Order | orders | customer_id | customer_id | Transactional (financial) |
| Order | orders | order_number | order_number | Transactional (financial) |
| Order | orders | status | status | Transactional (financial) |
| Order | orders | subtotal_minor | subtotal_minor | Transactional (financial) |
| Order | orders | shipping_minor | shipping_minor | Transactional (financial) |
| Order | orders | total_minor | total_minor | Transactional (financial) |
| Order | orders | currency | currency | Transactional (financial) |
| Order | orders | idempotency_key | idempotency_key | Transactional (financial) |
| Order | orders | created_at | created_at | Transactional (financial) |
| OrderItem | order_items | id | id | Transactional (financial) |
| OrderItem | order_items | order_id | order_id | Transactional (financial) |
| OrderItem | order_items | variant_id | variant_id | Transactional (financial) |
| OrderItem | order_items | supplier_offer_id | supplier_offer_id | Transactional (financial) |
| OrderItem | order_items | qty | qty | Transactional (financial) |
| OrderItem | order_items | unit_price_minor | unit_price_minor | Transactional (financial) |
| OrderItem | order_items | unit_cost_minor_snapshot | unit_cost_minor_snapshot | Transactional (financial) |
| PaymentReference | payment_references | id | id | Transactional (financial reference only) |
| PaymentReference | payment_references | workspace_id | workspace_id | Transactional (financial reference only) |
| PaymentReference | payment_references | order_id | order_id | Transactional (financial reference only) |
| PaymentReference | payment_references | provider_id | provider_id | Transactional (financial reference only) |
| PaymentReference | payment_references | provider_ref | provider_ref | Transactional (financial reference only) |
| PaymentReference | payment_references | status | status | Transactional (financial reference only) |
| PaymentReference | payment_references | amount_minor | amount_minor | Transactional (financial reference only) |
| PaymentReference | payment_references | raw_event_hash | raw_event_hash | Transactional (financial reference only) |
| PaymentReference | payment_references | updated_at | updated_at | Transactional (financial reference only) |
| Fulfillment | fulfillments | id | id | Transactional |
| Fulfillment | fulfillments | workspace_id | workspace_id | Transactional |
| Fulfillment | fulfillments | order_id | order_id | Transactional |
| Fulfillment | fulfillments | supplier_id | supplier_id | Transactional |
| Fulfillment | fulfillments | courier | courier | Transactional |
| Fulfillment | fulfillments | tracking_number | tracking_number | Transactional |
| Fulfillment | fulfillments | status | status | Transactional |
| Fulfillment | fulfillments | eta | eta | Transactional |
| Fulfillment | fulfillments | exception_code | exception_code | Transactional |
| SupportTicket | support_tickets | id | id | Transactional (personal data) |
| SupportTicket | support_tickets | workspace_id | workspace_id | Transactional (personal data) |
| SupportTicket | support_tickets | customer_id | customer_id nullable | Transactional (personal data) |
| SupportTicket | support_tickets | order_id | order_id nullable | Transactional (personal data) |
| SupportTicket | support_tickets | subject | subject | Transactional (personal data) |
| SupportTicket | support_tickets | status | status | Transactional (personal data) |
| SupportTicket | support_tickets | channel | channel | Transactional (personal data) |
| ReturnRequest | return_requests | id | id | Transactional (financial impact) |
| ReturnRequest | return_requests | workspace_id | workspace_id | Transactional (financial impact) |
| ReturnRequest | return_requests | order_id | order_id | Transactional (financial impact) |
| ReturnRequest | return_requests | reason_code | reason_code | Transactional (financial impact) |
| ReturnRequest | return_requests | status | status | Transactional (financial impact) |
| ReturnRequest | return_requests | approval_id | approval_id | Transactional (financial impact) |
| ProductResearch | product_research | id | id | Research |
| ProductResearch | product_research | workspace_id | workspace_id | Research |
| ProductResearch | product_research | run_id | run_id | Research |
| ProductResearch | product_research | query_json | query_json | Research |
| ProductResearch | product_research | score | score | Research |
| ProductResearch | product_research | score_breakdown_json | score_breakdown_json | Research |
| ProductResearch | product_research | recommendation | recommendation | Research |
| ProductResearch | product_research | status | status | Research |
| ResearchEvidence | research_evidence | id | id | Research |
| ResearchEvidence | research_evidence | workspace_id | workspace_id | Research |
| ResearchEvidence | research_evidence | research_id | research_id | Research |
| ResearchEvidence | research_evidence | provider_id | provider_id | Research |
| ResearchEvidence | research_evidence | source_url | source_url | Research |
| ResearchEvidence | research_evidence | retrieved_at | retrieved_at | Research |
| ResearchEvidence | research_evidence | evidence_type | evidence_type | Research |
| ResearchEvidence | research_evidence | excerpt | excerpt | Research |
| ResearchEvidence | research_evidence | excerpt_sha256 | excerpt_sha256 | Research |
| ResearchEvidence | research_evidence | confidence | confidence | Research |
| ResearchEvidence | research_evidence | accepted | accepted | Research |
| AgentRun | agent_runs | id | id | Agent execution |
| AgentRun | agent_runs | workspace_id | workspace_id | Agent execution |
| AgentRun | agent_runs | workflow_id | workflow_id | Agent execution |
| AgentRun | agent_runs | thread_id | thread_id | Agent execution |
| AgentRun | agent_runs | status | status | Agent execution |
| AgentRun | agent_runs | started_by | started_by | Agent execution |
| AgentRun | agent_runs | budget_json | budget_json | Agent execution |
| AgentRun | agent_runs | usage_json | usage_json | Agent execution |
| AgentRun | agent_runs | error_code | error_code | Agent execution |
| AgentRun | agent_runs | correlation_id | correlation_id | Agent execution |
| AgentRun | agent_runs | started_at | started_at | Agent execution |
| AgentRun | agent_runs | ended_at | ended_at | Agent execution |
| AgentState | LangGraph | thread_id | thread_id | Agent execution (opaque) |
| AgentState | LangGraph | checkpoint_ns | checkpoint_ns | Agent execution (opaque) |
| AgentState | LangGraph | checkpoint_id | checkpoint_id | Agent execution (opaque) |
| AgentState | LangGraph | blob | blob | Agent execution (opaque) |
| Approval | approval_requests | id | id | Governance |
| Approval | approval_requests | workspace_id | workspace_id | Governance |
| Approval | approval_requests | resource_type | resource_type | Governance |
| Approval | approval_requests | resource_id | resource_id | Governance |
| Approval | approval_requests | action | action | Governance |
| Approval | approval_requests | requested_by | requested_by | Governance |
| Approval | approval_requests | status | status | Governance |
| Approval | approval_requests | decided_by | decided_by | Governance |
| Approval | approval_requests | decision_note | decision_note | Governance |
| Approval | approval_requests | decided_at | decided_at | Governance |
| Provider | provider_policies | provider_id | provider_id | Configuration |
| Provider | provider_policies | capability | capability | Configuration |
| Provider | provider_policies | enabled | enabled | Configuration |
| Provider | provider_policies | mode | mode | Configuration |
| Provider | provider_policies | timeout_seconds | timeout_seconds | Configuration |
| Provider | provider_policies | max_retries | max_retries | Configuration |
| Provider | provider_policies | daily_request_limit | daily_request_limit | Configuration |
| Provider | provider_policies | cost_class | cost_class | Configuration |
| ProviderUsage | provider_usage | id | id | Operational metering |
| ProviderUsage | provider_usage | workspace_id | workspace_id | Operational metering |
| ProviderUsage | provider_usage | provider_id | provider_id | Operational metering |
| ProviderUsage | provider_usage | run_id | run_id | Operational metering |
| ProviderUsage | provider_usage | calls | calls | Operational metering |
| ProviderUsage | provider_usage | units | units | Operational metering |
| ProviderUsage | provider_usage | est_cost_minor | est_cost_minor | Operational metering |
| ProviderUsage | provider_usage | day | day | Operational metering |
| AuditEvent | audit_events | id | id | Audit (append-only) |
| AuditEvent | audit_events | workspace_id | workspace_id | Audit (append-only) |
| AuditEvent | audit_events | actor_id | actor_id | Audit (append-only) |
| AuditEvent | audit_events | action | action | Audit (append-only) |
| AuditEvent | audit_events | resource_type | resource_type | Audit (append-only) |
| AuditEvent | audit_events | resource_id | resource_id | Audit (append-only) |
| AuditEvent | audit_events | correlation_id | correlation_id | Audit (append-only) |
| AuditEvent | audit_events | details_json | details_json | Audit (append-only) |
| AuditEvent | audit_events | created_at | created_at | Audit (append-only) |
| AnalyticsEvent | analytics_events | id | id | Analytics |
| AnalyticsEvent | analytics_events | workspace_id | workspace_id | Analytics |
| AnalyticsEvent | analytics_events | event_name | event_name | Analytics |
| AnalyticsEvent | analytics_events | anonymous_id_hash | anonymous_id_hash | Analytics |
| AnalyticsEvent | analytics_events | customer_id | customer_id nullable | Analytics |
| AnalyticsEvent | analytics_events | properties_json | properties_json | Analytics |
| AnalyticsEvent | analytics_events | occurred_at | occurred_at | Analytics |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
