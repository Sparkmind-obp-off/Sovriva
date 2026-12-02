# Traceability Matrix

| Field | Value |
|---|---|
| Document ID | ZOV-00-010 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Technical Writer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

Chain: Business Objective -> Product Requirement -> User Journey -> UX/UI Screen -> API Contract -> Data Entity -> Agent Workflow -> Test Case -> Acceptance Criteria.

| Business objective | Requirement | Journey | Screen | API | Entity | Workflow | Test case | Acceptance criteria |
|---|---|---|---|---|---|---|---|---|
| BO-03 | FR-001 Operator authentication | OJ-01 | SCR-O01 | GET /api/v1/me | User | - | TC-001 | AC-001, AC-002 |
| BO-03 | FR-002 Workspace onboarding and setup | OJ-02 | SCR-O02, SCR-O03 | POST /api/v1/workspaces<br>PATCH /api/v1/workspaces/{workspace_id}/settings | Workspace | - | TC-002 | AC-003 |
| BO-03 | FR-003 Membership and role management | OJ-02 | SCR-O22 | GET /api/v1/admin/members<br>POST /api/v1/admin/members<br>PATCH /api/v1/admin/members/{user_id} | User, Role, Permission | - | TC-003 | AC-004, AC-005 |
| BO-03 | FR-004 Server-side authorization | OJ-01 | (all) | (all) | Permission, Role | - | TC-004 | AC-006, AC-007 |
| BO-01 | FR-005 Category management | OJ-03 | SCR-O07 | GET /api/v1/categories<br>POST /api/v1/categories<br>PATCH /api/v1/categories/{category_id} | Category | - | TC-005 | AC-008 |
| BO-01 | FR-006 Product catalog lifecycle | OJ-09 | SCR-O05, SCR-O06 | GET /api/v1/products<br>POST /api/v1/products<br>PATCH /api/v1/products/{product_id} | Product, ProductVariant | - | TC-006 | AC-009, AC-010 |
| BO-02 | FR-007 Product media storage | OJ-09 | SCR-O06, SCR-C06 | POST /api/v1/products/{product_id}/media<br>DELETE /api/v1/products/{product_id}/media/{media_id} | ProductMedia | - | TC-007 | AC-011 |
| BO-04 | FR-008 Product research request | OJ-04 | SCR-O08 | POST /api/v1/research/requests<br>GET /api/v1/research/requests | ProductResearch, AgentRun | WF-01 | TC-008 | AC-012 |
| BO-04 | FR-009 Evidence collection with provenance | OJ-04 | SCR-O09 | GET /api/v1/research/{research_id}/evidence | ResearchEvidence | WF-01 | TC-009 | AC-013 |
| BO-01 | FR-010 Product evaluation scoring | OJ-05 | SCR-O09 | GET /api/v1/research/{research_id} | ProductResearch | WF-01 | TC-010 | AC-014 |
| BO-02 | FR-011 Supplier directory | OJ-06 | SCR-O10, SCR-O11 | GET /api/v1/suppliers<br>POST /api/v1/suppliers<br>PATCH /api/v1/suppliers/{supplier_id} | Supplier | - | TC-011 | AC-015 |
| BO-02 | FR-012 Supplier qualification | OJ-06 | SCR-O12 | POST /api/v1/suppliers/{supplier_id}/qualifications<br>GET /api/v1/suppliers/{supplier_id}/qualifications | SupplierQualification, Approval | WF-02 | TC-012 | AC-016 |
| BO-02 | FR-013 Supplier offers and freshness | OJ-06 | SCR-O11 | GET /api/v1/suppliers/{supplier_id}/offers<br>POST /api/v1/suppliers/{supplier_id}/offers | SupplierProduct, Cost, InventorySnapshot | WF-06 | TC-013 | AC-017 |
| BO-01 | FR-014 Deterministic margin calculation | OJ-07 | SCR-O13 | POST /api/v1/pricing/margin-calculations | Price, Cost | WF-03 | TC-014 | AC-018 |
| BO-03 | FR-015 Price change approval | OJ-07 | SCR-O13, SCR-O17 | POST /api/v1/pricing/price-changes | Price, Approval | WF-07 | TC-015 | AC-019 |
| BO-03 | FR-016 Product approval | OJ-08 | SCR-O14, SCR-O17 | POST /api/v1/approvals/{approval_id}/decision | Approval, Product | WF-01 | TC-016 | AC-020, AC-021 |
| BO-02 | FR-017 Publication readiness gate | OJ-09 | SCR-O14 | POST /api/v1/products/{product_id}/publish-requests | Product, Approval | - | TC-017 | AC-022 |
| BO-04 | FR-018 Agent run monitoring | OJ-05 | SCR-O15 | GET /api/v1/agent-runs | AgentRun | WF-01..WF-08 | TC-018 | AC-023 |
| BO-03 | FR-019 Agent run detail, cancel and resume | OJ-05 | SCR-O16 | GET /api/v1/agent-runs/{run_id}<br>POST /api/v1/agent-runs/{run_id}/cancel | AgentRun, AgentState | WF-01 | TC-019 | AC-024 |
| BO-03 | FR-020 Human approval queue | OJ-08 | SCR-O17 | GET /api/v1/approvals<br>GET /api/v1/approvals/{approval_id} | Approval | - | TC-020 | AC-025 |
| BO-05 | FR-021 Provider registry and kill switch | OJ-03 | SCR-O21 | GET /api/v1/providers<br>POST /api/v1/providers/{provider_id}/activation-requests<br>POST /api/v1/providers/{provider_id}/kill | Provider | - | TC-021 | AC-026 |
| BO-03 | FR-022 Audit log | OJ-13 | SCR-O23 | GET /api/v1/admin/audit-events | AuditEvent | - | TC-022 | AC-027 |
| BO-01 | FR-023 Executive dashboard | OJ-13 | SCR-O04 | GET /api/v1/analytics/summary | (derived) | - | TC-023 | AC-028 |
| BO-06 | FR-024 Analytics and funnel reports | OJ-13 | SCR-O20 | GET /api/v1/analytics/funnel<br>GET /api/v1/analytics/products | (derived), AnalyticsEvent | - | TC-024 | AC-029 |
| BO-02 | FR-025 Order operations | OJ-10 | SCR-O18 | GET /api/v1/orders<br>GET /api/v1/orders/{order_id}<br>POST /api/v1/orders/{order_id}/transitions | Order, OrderItem | WF-08 | TC-025 | AC-030 |
| BO-02 | FR-026 Fulfillment monitoring | OJ-11 | SCR-O19 | GET /api/v1/fulfillments<br>PATCH /api/v1/fulfillments/{fulfillment_id} | Fulfillment | WF-08 | TC-026 | AC-031 |
| BO-03 | FR-027 Workspace settings | OJ-03 | SCR-O24 | GET /api/v1/workspaces/{workspace_id}/settings<br>PATCH /api/v1/workspaces/{workspace_id}/settings | Workspace | - | TC-027 | AC-032 |
| BO-01 | FR-028 Storefront browsing | CJ-02 | SCR-C01, SCR-C02, SCR-C04 | GET /api/v1/storefront/categories<br>GET /api/v1/storefront/products | Product, Category, Price | - | TC-028 | AC-033 |
| BO-01 | FR-029 Product search | CJ-02 | SCR-C03 | GET /api/v1/storefront/search | Product | - | TC-029 | AC-034 |
| BO-02 | FR-030 Product detail and gallery | CJ-04 | SCR-C05, SCR-C06 | GET /api/v1/storefront/products/{slug} | Product, ProductVariant, ProductMedia, Price | - | TC-030 | AC-035 |
| BO-06 | FR-031 Cart | CJ-05 | SCR-C07 | GET /api/v1/storefront/cart<br>PUT /api/v1/storefront/cart/items/{variant_id} | Cart | - | TC-031 | AC-036 |
| BO-01 | FR-032 Checkout and order creation | CJ-06 | SCR-C08, SCR-C10 | POST /api/v1/storefront/checkout | Order, OrderItem, Customer | - | TC-032 | AC-037, AC-038 |
| BO-02 | FR-033 Payment status | CJ-07 | SCR-C09 | GET /api/v1/storefront/orders/{order_id}/payment<br>POST /api/v1/webhooks/payments/{provider_id} | PaymentReference | - | TC-033 | AC-039 |
| BO-02 | FR-034 Order tracking | CJ-09 | SCR-C11 | GET /api/v1/storefront/orders/{order_id}/tracking | Fulfillment | - | TC-034 | AC-040 |
| BO-06 | FR-035 Customer account and purchase history | CJ-12 | SCR-C12, SCR-C13 | GET /api/v1/storefront/me<br>GET /api/v1/storefront/me/orders | Customer, Order | - | TC-035 | AC-041 |
| BO-02 | FR-036 Customer support request | CJ-11 | SCR-C14 | POST /api/v1/storefront/support-tickets | SupportTicket | WF-05 | TC-036 | AC-042 |
| BO-02 | FR-037 Returns and refund request | CJ-10 | SCR-C15 | POST /api/v1/storefront/return-requests | ReturnRequest, Approval | - | TC-037 | AC-043 |
| BO-04 | FR-038 Support reply drafting | OJ-12 | SCR-O18 | POST /api/v1/support-tickets/{ticket_id}/draft-replies | SupportTicket, AgentRun | WF-05 | TC-038 | AC-044 |
| BO-04 | FR-039 Catalog content drafting | OJ-09 | SCR-O06 | POST /api/v1/products/{product_id}/content-drafts | Product, AgentRun | WF-04 | TC-039 | AC-045 |
| BO-05 | FR-040 Cost and quota governance | OJ-03 | SCR-O21, SCR-O15 | GET /api/v1/providers/usage | Provider, ProviderUsage, AgentRun | WF-01..WF-08 | TC-040 | AC-046 |

### Objectives coverage
| Objective | Requirements |
|---|---|
| BO-01 Validate a profitable product/category fit in Indonesia with Rp0 upfront capital | FR-005, FR-006, FR-010, FR-014, FR-023, FR-028, FR-029, FR-032 |
| BO-02 Deliver reliable fulfillment and earn customer trust | FR-007, FR-011, FR-012, FR-013, FR-017, FR-025, FR-026, FR-030, FR-033, FR-034, FR-036, FR-037 |
| BO-03 Keep human accountability over every sensitive action | FR-001, FR-002, FR-003, FR-004, FR-015, FR-016, FR-019, FR-020, FR-022, FR-027 |
| BO-04 Reduce operator effort in research and supplier evaluation through bounded agents | FR-008, FR-009, FR-018, FR-038, FR-039 |
| BO-05 Operate within the Rp0-first resource policy | FR-021, FR-040 |
| BO-06 Grow repeat purchase and customer lifetime value | FR-024, FR-031, FR-035 |

### Screen coverage
| Screen | Requirements |
|---|---|
| SCR-C01 Homepage | FR-028 |
| SCR-C02 Category listing | FR-028 |
| SCR-C03 Search results | FR-029 |
| SCR-C04 Product listing | FR-028 |
| SCR-C05 Product detail | FR-030 |
| SCR-C06 Product image gallery | FR-007, FR-030 |
| SCR-C07 Cart | FR-031 |
| SCR-C08 Checkout | FR-032 |
| SCR-C09 Payment status | FR-033 |
| SCR-C10 Order confirmation | FR-032 |
| SCR-C11 Order tracking | FR-034 |
| SCR-C12 Customer account | FR-035 |
| SCR-C13 Purchase history | FR-035 |
| SCR-C14 Customer support | FR-036 |
| SCR-C15 Returns and refund information | FR-037 |
| SCR-O01 Login | FR-001 |
| SCR-O02 Onboarding | FR-002 |
| SCR-O03 Workspace setup | FR-002 |
| SCR-O04 Executive dashboard | FR-023 |
| SCR-O05 Product catalog | FR-006 |
| SCR-O06 Product detail management | FR-006, FR-007, FR-039 |
| SCR-O07 Category management | FR-005 |
| SCR-O08 Product research | FR-008 |
| SCR-O09 Product opportunity detail | FR-009, FR-010 |
| SCR-O10 Supplier directory | FR-011 |
| SCR-O11 Supplier profile | FR-011, FR-013 |
| SCR-O12 Supplier qualification | FR-012 |
| SCR-O13 Margin calculator | FR-014, FR-015 |
| SCR-O14 Product approval | FR-016, FR-017 |
| SCR-O15 Agent run monitor | FR-018, FR-040 |
| SCR-O16 Agent run detail | FR-019 |
| SCR-O17 Human approval queue | FR-015, FR-016, FR-020 |
| SCR-O18 Order operations | FR-025, FR-038 |
| SCR-O19 Fulfillment monitoring | FR-026 |
| SCR-O20 Analytics | FR-024 |
| SCR-O21 Provider configuration | FR-021, FR-040 |
| SCR-O22 Role and permission management | FR-003 |
| SCR-O23 Audit log | FR-022 |
| SCR-O24 Settings | FR-027 |

### Workflow coverage
| Workflow | Requirements |
|---|---|
| WF-01 Product Research and Readiness | FR-008, FR-009, FR-010, FR-016, FR-040 |
| WF-02 Supplier Qualification | FR-012 |
| WF-03 Margin Analysis | FR-014 |
| WF-04 Catalog Content Drafting | FR-039 |
| WF-05 Support Reply Drafting | FR-036, FR-038 |
| WF-06 Offer Freshness Monitor | FR-013 |
| WF-07 Price Change Approval | FR-015 |
| WF-08 Order Exception Triage | FR-025, FR-026 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md](../05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md)
- [00_FOUNDATION/DOCUMENTATION_COMPLETENESS.md](DOCUMENTATION_COMPLETENESS.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
