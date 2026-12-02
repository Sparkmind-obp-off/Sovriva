# Functional Requirements

| Field | Value |
|---|---|
| Document ID | ZOV-05-002 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Product Manager |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

### FR-001 Operator authentication
| Attribute | Value |
|---|---|
| Description | Operators sign in with Clerk; every protected API verifies the session token server-side (signature, issuer, expiry, authorized party) and fails closed. |
| User/business need | Only known people may reach commerce operations. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | Clerk instance (owner-provided) |
| Acceptance criteria | AC-001, AC-002 |
| Verification method | Unit + API test with fake verifier; compatibility spike for real verifier |
| Related UI screen | SCR-O01 |
| Related API | `GET /api/v1/me` |
| Related data entity | User |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-01 |
| Test case | TC-001 |

### FR-002 Workspace onboarding and setup
| Attribute | Value |
|---|---|
| Description | First owner creates the ZOVRENA workspace (name, slug, currency IDR, timezone Asia/Jakarta, default fulfillment model). |
| User/business need | A tenant boundary must exist before any data is created. |
| Priority (MoSCoW) | Should |
| Release | MVP-1 |
| Dependencies | FR-001 |
| Acceptance criteria | AC-003 |
| Verification method | API + schema test |
| Related UI screen | SCR-O02, SCR-O03 |
| Related API | `POST /api/v1/workspaces`<br>`PATCH /api/v1/workspaces/{workspace_id}/settings` |
| Related data entity | Workspace |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-02 |
| Test case | TC-002 |

### FR-003 Membership and role management
| Attribute | Value |
|---|---|
| Description | Owner/admin invite members, assign roles (owner, admin, operator, analyst) and suspend members. Admin cannot grant owner. |
| User/business need | Least-privilege staffing. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-001, FR-002 |
| Acceptance criteria | AC-004, AC-005 |
| Verification method | API test + permission matrix test |
| Related UI screen | SCR-O22 |
| Related API | `GET /api/v1/admin/members`<br>`POST /api/v1/admin/members`<br>`PATCH /api/v1/admin/members/{user_id}` |
| Related data entity | User, Role, Permission |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-02 |
| Test case | TC-003 |

### FR-004 Server-side authorization
| Attribute | Value |
|---|---|
| Description | Every request is authorized from verified identity + stored membership + permission matrix; client-supplied roles/workspace IDs are never trusted. |
| User/business need | Prevent privilege escalation and tenant leakage. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-001, FR-003 |
| Acceptance criteria | AC-006, AC-007 |
| Verification method | Parametrized permission-matrix test |
| Related UI screen | (all) |
| Related API | `(all)` |
| Related data entity | Permission, Role |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-01 |
| Test case | TC-004 |

### FR-005 Category management
| Attribute | Value |
|---|---|
| Description | Create, rename, nest (max depth 3), activate/deactivate categories. |
| User/business need | Catalog navigation and category strategy. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-004 |
| Acceptance criteria | AC-008 |
| Verification method | Schema + API test |
| Related UI screen | SCR-O07 |
| Related API | `GET /api/v1/categories`<br>`POST /api/v1/categories`<br>`PATCH /api/v1/categories/{category_id}` |
| Related data entity | Category |
| Related agent workflow | - |
| Business objective | BO-01 |
| Journey stage | OJ-03 |
| Test case | TC-005 |

### FR-006 Product catalog lifecycle
| Attribute | Value |
|---|---|
| Description | Products move through candidate -> researching -> review -> approved -> published -> paused/rejected; variants hold SKU-level attributes. |
| User/business need | Single controlled catalog source of truth. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-005 |
| Acceptance criteria | AC-009, AC-010 |
| Verification method | State-machine unit test + API test |
| Related UI screen | SCR-O05, SCR-O06 |
| Related API | `GET /api/v1/products`<br>`POST /api/v1/products`<br>`PATCH /api/v1/products/{product_id}` |
| Related data entity | Product, ProductVariant |
| Related agent workflow | - |
| Business objective | BO-01 |
| Journey stage | OJ-09 |
| Test case | TC-006 |

### FR-007 Product media storage
| Attribute | Value |
|---|---|
| Description | Upload product images to R2 (JPEG/PNG/WebP, <= 5 MB each, <= 10 per product), store metadata in D1, serve via Worker. |
| User/business need | Customers evaluate products visually. |
| Priority (MoSCoW) | Should |
| Release | MVP-2 |
| Dependencies | FR-006, R2 bucket |
| Acceptance criteria | AC-011 |
| Verification method | Integration test against local R2 (Miniflare) |
| Related UI screen | SCR-O06, SCR-C06 |
| Related API | `POST /api/v1/products/{product_id}/media`<br>`DELETE /api/v1/products/{product_id}/media/{media_id}` |
| Related data entity | ProductMedia |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | OJ-09 |
| Test case | TC-007 |

### FR-008 Product research request
| Attribute | Value |
|---|---|
| Description | Operator submits a research request (keyword/category, target price band, constraints); a WF-01 run is created with a thread_id and budget. |
| User/business need | Structured, repeatable product discovery. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-004 |
| Acceptance criteria | AC-012 |
| Verification method | API + graph test (mock providers) |
| Related UI screen | SCR-O08 |
| Related API | `POST /api/v1/research/requests`<br>`GET /api/v1/research/requests` |
| Related data entity | ProductResearch, AgentRun |
| Related agent workflow | WF-01 |
| Business objective | BO-04 |
| Journey stage | OJ-04 |
| Test case | TC-008 |

### FR-009 Evidence collection with provenance
| Attribute | Value |
|---|---|
| Description | Each evidence item stores source URL, provider, retrieved_at, excerpt hash, evidence type and confidence; provider content is treated as untrusted data. |
| User/business need | Recommendations must be traceable to sources. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-008, FR-040 |
| Acceptance criteria | AC-013 |
| Verification method | Graph node unit test |
| Related UI screen | SCR-O09 |
| Related API | `GET /api/v1/research/{research_id}/evidence` |
| Related data entity | ResearchEvidence |
| Related agent workflow | WF-01 |
| Business objective | BO-04 |
| Journey stage | OJ-04 |
| Test case | TC-009 |

### FR-010 Product evaluation scoring
| Attribute | Value |
|---|---|
| Description | A deterministic rubric (demand signal, competition, margin potential, shipping risk, return risk, compliance flags) produces a 0-100 score with per-criterion explanation; an LLM may only write the narrative. |
| User/business need | Comparable, explainable decisions. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-009, FR-014 |
| Acceptance criteria | AC-014 |
| Verification method | Property/unit test |
| Related UI screen | SCR-O09 |
| Related API | `GET /api/v1/research/{research_id}` |
| Related data entity | ProductResearch |
| Related agent workflow | WF-01 |
| Business objective | BO-01 |
| Journey stage | OJ-05 |
| Test case | TC-010 |

### FR-011 Supplier directory
| Attribute | Value |
|---|---|
| Description | Create and maintain suppliers (name, location, channel, contact, fulfillment model, status). |
| User/business need | Know who fulfils what. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-004 |
| Acceptance criteria | AC-015 |
| Verification method | Existing schema test + API test |
| Related UI screen | SCR-O10, SCR-O11 |
| Related API | `GET /api/v1/suppliers`<br>`POST /api/v1/suppliers`<br>`PATCH /api/v1/suppliers/{supplier_id}` |
| Related data entity | Supplier |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | OJ-06 |
| Test case | TC-011 |

### FR-012 Supplier qualification
| Attribute | Value |
|---|---|
| Description | Checklist + score: identity/legal evidence, product quality sample, packaging, lead time, return terms, communication responsiveness, price stability; final status requires human decision. |
| User/business need | Avoid unreliable suppliers. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-011 |
| Acceptance criteria | AC-016 |
| Verification method | API + graph test |
| Related UI screen | SCR-O12 |
| Related API | `POST /api/v1/suppliers/{supplier_id}/qualifications`<br>`GET /api/v1/suppliers/{supplier_id}/qualifications` |
| Related data entity | SupplierQualification, Approval |
| Related agent workflow | WF-02 |
| Business objective | BO-02 |
| Journey stage | OJ-06 |
| Test case | TC-012 |

### FR-013 Supplier offers and freshness
| Attribute | Value |
|---|---|
| Description | Supplier offers store cost, shipping cost, stock snapshot, lead time, source URL and checked_at; offers older than the freshness window (default 72 h) are flagged stale. |
| User/business need | Prices and stock change; stale data causes losses. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-011 |
| Acceptance criteria | AC-017 |
| Verification method | Unit + API test |
| Related UI screen | SCR-O11 |
| Related API | `GET /api/v1/suppliers/{supplier_id}/offers`<br>`POST /api/v1/suppliers/{supplier_id}/offers` |
| Related data entity | SupplierProduct, Cost, InventorySnapshot |
| Related agent workflow | WF-06 |
| Business objective | BO-02 |
| Journey stage | OJ-06 |
| Test case | TC-013 |

### FR-014 Deterministic margin calculation
| Attribute | Value |
|---|---|
| Description | Contribution margin = price - (supplier cost + shipping + platform fee + payment fee + other variable costs); integer minor units (IDR); no LLM arithmetic. |
| User/business need | Pricing decisions need exact numbers. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | - |
| Acceptance criteria | AC-018 |
| Verification method | Existing unit test `test_margin_is_deterministic` |
| Related UI screen | SCR-O13 |
| Related API | `POST /api/v1/pricing/margin-calculations` |
| Related data entity | Price, Cost |
| Related agent workflow | WF-03 |
| Business objective | BO-01 |
| Journey stage | OJ-07 |
| Test case | TC-014 |

### FR-015 Price change approval
| Attribute | Value |
|---|---|
| Description | Any change to a live selling price creates an approval request with old/new price and resulting margin; applies only after approval. |
| User/business need | Price changes are sensitive business actions. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-014, FR-020 |
| Acceptance criteria | AC-019 |
| Verification method | API test |
| Related UI screen | SCR-O13, SCR-O17 |
| Related API | `POST /api/v1/pricing/price-changes` |
| Related data entity | Price, Approval |
| Related agent workflow | WF-07 |
| Business objective | BO-03 |
| Journey stage | OJ-07 |
| Test case | TC-015 |

### FR-016 Product approval
| Attribute | Value |
|---|---|
| Description | Human approves/rejects a research recommendation with a mandatory note; approval resumes the WF-01 thread via interrupt resume. |
| User/business need | Agents recommend, humans decide. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-010, FR-020 |
| Acceptance criteria | AC-020, AC-021 |
| Verification method | API + graph resume test |
| Related UI screen | SCR-O14, SCR-O17 |
| Related API | `POST /api/v1/approvals/{approval_id}/decision` |
| Related data entity | Approval, Product |
| Related agent workflow | WF-01 |
| Business objective | BO-03 |
| Journey stage | OJ-08 |
| Test case | TC-016 |

### FR-017 Publication readiness gate
| Attribute | Value |
|---|---|
| Description | Product can be published only when: approved product, approved supplier, fresh offer, margin >= policy floor, media present, compliance flags cleared, owner approval of publication. |
| User/business need | Never publish an unready product. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-012..FR-016 |
| Acceptance criteria | AC-022 |
| Verification method | API test |
| Related UI screen | SCR-O14 |
| Related API | `POST /api/v1/products/{product_id}/publish-requests` |
| Related data entity | Product, Approval |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | OJ-09 |
| Test case | TC-017 |

### FR-018 Agent run monitoring
| Attribute | Value |
|---|---|
| Description | List runs with workflow, status, started_by, duration, cost estimate, provider calls, pending interrupts. |
| User/business need | Operators supervise agents. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-008 |
| Acceptance criteria | AC-023 |
| Verification method | API test |
| Related UI screen | SCR-O15 |
| Related API | `GET /api/v1/agent-runs` |
| Related data entity | AgentRun |
| Related agent workflow | WF-01..WF-08 |
| Business objective | BO-04 |
| Journey stage | OJ-05 |
| Test case | TC-018 |

### FR-019 Agent run detail, cancel and resume
| Attribute | Value |
|---|---|
| Description | Show node timeline, state snapshot (redacted), evidence, errors; allow cancel of running/waiting runs; resume only through approval decision. |
| User/business need | Debuggability and control. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-018 |
| Acceptance criteria | AC-024 |
| Verification method | Graph + API test |
| Related UI screen | SCR-O16 |
| Related API | `GET /api/v1/agent-runs/{run_id}`<br>`POST /api/v1/agent-runs/{run_id}/cancel` |
| Related data entity | AgentRun, AgentState |
| Related agent workflow | WF-01 |
| Business objective | BO-03 |
| Journey stage | OJ-05 |
| Test case | TC-019 |

### FR-020 Human approval queue
| Attribute | Value |
|---|---|
| Description | Unified queue of pending approvals (product, supplier, price, publication, provider activation, refund) filtered by type/age/risk. |
| User/business need | One place for accountable decisions. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-004 |
| Acceptance criteria | AC-025 |
| Verification method | API test |
| Related UI screen | SCR-O17 |
| Related API | `GET /api/v1/approvals`<br>`GET /api/v1/approvals/{approval_id}` |
| Related data entity | Approval |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-08 |
| Test case | TC-020 |

### FR-021 Provider registry and kill switch
| Attribute | Value |
|---|---|
| Description | View provider policy (enabled, mode, timeout, retries, daily limit, cost class); activation requires owner approval; kill switch disables immediately. |
| User/business need | Rp0-first and safety. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-020 |
| Acceptance criteria | AC-026 |
| Verification method | Existing unit test + API test |
| Related UI screen | SCR-O21 |
| Related API | `GET /api/v1/providers`<br>`POST /api/v1/providers/{provider_id}/activation-requests`<br>`POST /api/v1/providers/{provider_id}/kill` |
| Related data entity | Provider |
| Related agent workflow | - |
| Business objective | BO-05 |
| Journey stage | OJ-03 |
| Test case | TC-021 |

### FR-022 Audit log
| Attribute | Value |
|---|---|
| Description | Append-only audit events for every state change and denial; searchable by actor, resource, action, correlation_id, date. |
| User/business need | Accountability and incident forensics. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-004 |
| Acceptance criteria | AC-027 |
| Verification method | API test |
| Related UI screen | SCR-O23 |
| Related API | `GET /api/v1/admin/audit-events` |
| Related data entity | AuditEvent |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-13 |
| Test case | TC-022 |

### FR-023 Executive dashboard
| Attribute | Value |
|---|---|
| Description | North Star (PFO), contribution margin, pending approvals, stale offers, agent success, provider spend. |
| User/business need | Owner sees business health at a glance. |
| Priority (MoSCoW) | Should |
| Release | MVP-1 |
| Dependencies | FR-022 |
| Acceptance criteria | AC-028 |
| Verification method | API + UI test |
| Related UI screen | SCR-O04 |
| Related API | `GET /api/v1/analytics/summary` |
| Related data entity | (derived) |
| Related agent workflow | - |
| Business objective | BO-01 |
| Journey stage | OJ-13 |
| Test case | TC-023 |

### FR-024 Analytics and funnel reports
| Attribute | Value |
|---|---|
| Description | Funnel (visit -> PDP -> cart -> checkout -> paid -> delivered), product profitability, supplier reliability. |
| User/business need | Evidence-led iteration. |
| Priority (MoSCoW) | Could |
| Release | Pilot |
| Dependencies | FR-032, event taxonomy |
| Acceptance criteria | AC-029 |
| Verification method | Unit test on aggregation |
| Related UI screen | SCR-O20 |
| Related API | `GET /api/v1/analytics/funnel`<br>`GET /api/v1/analytics/products` |
| Related data entity | (derived), AnalyticsEvent |
| Related agent workflow | - |
| Business objective | BO-06 |
| Journey stage | OJ-13 |
| Test case | TC-024 |

### FR-025 Order operations
| Attribute | Value |
|---|---|
| Description | List/filter orders, view items, payment reference, fulfillment status; manual status transitions with reason; cancellation requires approval when paid. |
| User/business need | Operate pilot orders. |
| Priority (MoSCoW) | Should |
| Release | Pilot |
| Dependencies | FR-032 |
| Acceptance criteria | AC-030 |
| Verification method | API test |
| Related UI screen | SCR-O18 |
| Related API | `GET /api/v1/orders`<br>`GET /api/v1/orders/{order_id}`<br>`POST /api/v1/orders/{order_id}/transitions` |
| Related data entity | Order, OrderItem |
| Related agent workflow | WF-08 |
| Business objective | BO-02 |
| Journey stage | OJ-10 |
| Test case | TC-025 |

### FR-026 Fulfillment monitoring
| Attribute | Value |
|---|---|
| Description | Track supplier handoff, AWB/tracking number, courier, ETA, exceptions (late, lost, damaged). |
| User/business need | Fulfillment reliability is a North Star input. |
| Priority (MoSCoW) | Should |
| Release | Pilot |
| Dependencies | FR-025 |
| Acceptance criteria | AC-031 |
| Verification method | Unit + API test |
| Related UI screen | SCR-O19 |
| Related API | `GET /api/v1/fulfillments`<br>`PATCH /api/v1/fulfillments/{fulfillment_id}` |
| Related data entity | Fulfillment |
| Related agent workflow | WF-08 |
| Business objective | BO-02 |
| Journey stage | OJ-11 |
| Test case | TC-026 |

### FR-027 Workspace settings
| Attribute | Value |
|---|---|
| Description | Margin floor %, freshness window, approval SLA, default currency, legal pages content, notification preferences. |
| User/business need | Policy is data, not code. |
| Priority (MoSCoW) | Should |
| Release | MVP-1 |
| Dependencies | FR-002 |
| Acceptance criteria | AC-032 |
| Verification method | API test |
| Related UI screen | SCR-O24 |
| Related API | `GET /api/v1/workspaces/{workspace_id}/settings`<br>`PATCH /api/v1/workspaces/{workspace_id}/settings` |
| Related data entity | Workspace |
| Related agent workflow | - |
| Business objective | BO-03 |
| Journey stage | OJ-03 |
| Test case | TC-027 |

### FR-028 Storefront browsing
| Attribute | Value |
|---|---|
| Description | Public home, category and product listing pages render only `published` products with current price. |
| User/business need | Customers discover products. |
| Priority (MoSCoW) | Must |
| Release | MVP-2 |
| Dependencies | FR-017 |
| Acceptance criteria | AC-033 |
| Verification method | API test |
| Related UI screen | SCR-C01, SCR-C02, SCR-C04 |
| Related API | `GET /api/v1/storefront/categories`<br>`GET /api/v1/storefront/products` |
| Related data entity | Product, Category, Price |
| Related agent workflow | - |
| Business objective | BO-01 |
| Journey stage | CJ-02 |
| Test case | TC-028 |

### FR-029 Product search
| Attribute | Value |
|---|---|
| Description | Keyword search over published titles/attributes with category filter and sort (relevance, price). |
| User/business need | Findability. |
| Priority (MoSCoW) | Should |
| Release | MVP-2 |
| Dependencies | FR-028 |
| Acceptance criteria | AC-034 |
| Verification method | API test |
| Related UI screen | SCR-C03 |
| Related API | `GET /api/v1/storefront/search` |
| Related data entity | Product |
| Related agent workflow | - |
| Business objective | BO-01 |
| Journey stage | CJ-02 |
| Test case | TC-029 |

### FR-030 Product detail and gallery
| Attribute | Value |
|---|---|
| Description | PDP with gallery, variants, price, stock indicator (fresh only), shipping estimate, return policy summary, supplier-neutral copy. |
| User/business need | Informed purchase decision. |
| Priority (MoSCoW) | Must |
| Release | MVP-2 |
| Dependencies | FR-007, FR-028 |
| Acceptance criteria | AC-035 |
| Verification method | API + UI test |
| Related UI screen | SCR-C05, SCR-C06 |
| Related API | `GET /api/v1/storefront/products/{slug}` |
| Related data entity | Product, ProductVariant, ProductMedia, Price |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | CJ-04 |
| Test case | TC-030 |

### FR-031 Cart
| Attribute | Value |
|---|---|
| Description | Guest or signed-in cart; quantities validated against fresh stock; prices re-validated at checkout. |
| User/business need | Multi-item purchase. |
| Priority (MoSCoW) | Should |
| Release | MVP-2 |
| Dependencies | FR-030 |
| Acceptance criteria | AC-036 |
| Verification method | API test |
| Related UI screen | SCR-C07 |
| Related API | `GET /api/v1/storefront/cart`<br>`PUT /api/v1/storefront/cart/items/{variant_id}` |
| Related data entity | Cart |
| Related agent workflow | - |
| Business objective | BO-06 |
| Journey stage | CJ-05 |
| Test case | TC-031 |

### FR-032 Checkout and order creation
| Attribute | Value |
|---|---|
| Description | Collect shipping address and contact, compute total (items + shipping), create order `pending_payment` with idempotency key; no payment capture without enabled provider. |
| User/business need | Convert intent into an order. |
| Priority (MoSCoW) | Must |
| Release | Pilot |
| Dependencies | FR-031, payment decision |
| Acceptance criteria | AC-037, AC-038 |
| Verification method | API test |
| Related UI screen | SCR-C08, SCR-C10 |
| Related API | `POST /api/v1/storefront/checkout` |
| Related data entity | Order, OrderItem, Customer |
| Related agent workflow | - |
| Business objective | BO-01 |
| Journey stage | CJ-06 |
| Test case | TC-032 |

### FR-033 Payment status
| Attribute | Value |
|---|---|
| Description | Order shows payment reference status (pending, paid, expired, failed, refunded) updated by verified provider webhook only. |
| User/business need | Trustworthy payment state. |
| Priority (MoSCoW) | Must |
| Release | Pilot |
| Dependencies | FR-032, payment provider approval |
| Acceptance criteria | AC-039 |
| Verification method | Webhook contract test |
| Related UI screen | SCR-C09 |
| Related API | `GET /api/v1/storefront/orders/{order_id}/payment`<br>`POST /api/v1/webhooks/payments/{provider_id}` |
| Related data entity | PaymentReference |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | CJ-07 |
| Test case | TC-033 |

### FR-034 Order tracking
| Attribute | Value |
|---|---|
| Description | Customer sees order timeline and tracking number/courier link. |
| User/business need | Reduce 'where is my order' contacts. |
| Priority (MoSCoW) | Should |
| Release | Pilot |
| Dependencies | FR-026 |
| Acceptance criteria | AC-040 |
| Verification method | API test |
| Related UI screen | SCR-C11 |
| Related API | `GET /api/v1/storefront/orders/{order_id}/tracking` |
| Related data entity | Fulfillment |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | CJ-09 |
| Test case | TC-034 |

### FR-035 Customer account and purchase history
| Attribute | Value |
|---|---|
| Description | Profile, addresses, order history, data deletion request entry point (UU PDP). |
| User/business need | Repeat purchase and data rights. |
| Priority (MoSCoW) | Should |
| Release | Pilot |
| Dependencies | FR-001 (customer sign-in) |
| Acceptance criteria | AC-041 |
| Verification method | API test |
| Related UI screen | SCR-C12, SCR-C13 |
| Related API | `GET /api/v1/storefront/me`<br>`GET /api/v1/storefront/me/orders` |
| Related data entity | Customer, Order |
| Related agent workflow | - |
| Business objective | BO-06 |
| Journey stage | CJ-12 |
| Test case | TC-035 |

### FR-036 Customer support request
| Attribute | Value |
|---|---|
| Description | Contact form tied to an order (optional) creating a support ticket; WhatsApp/email links shown only when configured. |
| User/business need | Accessible support builds trust. |
| Priority (MoSCoW) | Should |
| Release | Pilot |
| Dependencies | - |
| Acceptance criteria | AC-042 |
| Verification method | API test |
| Related UI screen | SCR-C14 |
| Related API | `POST /api/v1/storefront/support-tickets` |
| Related data entity | SupportTicket |
| Related agent workflow | WF-05 |
| Business objective | BO-02 |
| Journey stage | CJ-11 |
| Test case | TC-036 |

### FR-037 Returns and refund request
| Attribute | Value |
|---|---|
| Description | Policy page + request form within the return window; every refund requires human approval. |
| User/business need | Clear, fair post-purchase handling. |
| Priority (MoSCoW) | Should |
| Release | Pilot |
| Dependencies | FR-032 |
| Acceptance criteria | AC-043 |
| Verification method | API test |
| Related UI screen | SCR-C15 |
| Related API | `POST /api/v1/storefront/return-requests` |
| Related data entity | ReturnRequest, Approval |
| Related agent workflow | - |
| Business objective | BO-02 |
| Journey stage | CJ-10 |
| Test case | TC-037 |

### FR-038 Support reply drafting
| Attribute | Value |
|---|---|
| Description | Agent drafts replies from order data and policy; human edits and sends; drafts never auto-send. |
| User/business need | Faster support without losing accountability. |
| Priority (MoSCoW) | Could |
| Release | Pilot |
| Dependencies | FR-036 |
| Acceptance criteria | AC-044 |
| Verification method | Graph test |
| Related UI screen | SCR-O18 |
| Related API | `POST /api/v1/support-tickets/{ticket_id}/draft-replies` |
| Related data entity | SupportTicket, AgentRun |
| Related agent workflow | WF-05 |
| Business objective | BO-04 |
| Journey stage | OJ-12 |
| Test case | TC-038 |

### FR-039 Catalog content drafting
| Attribute | Value |
|---|---|
| Description | Agent drafts title, description, attributes in Bahasa Indonesia from verified facts only; flags unverifiable claims. |
| User/business need | Consistent listings with less effort. |
| Priority (MoSCoW) | Could |
| Release | MVP-2 |
| Dependencies | FR-006 |
| Acceptance criteria | AC-045 |
| Verification method | Graph eval test |
| Related UI screen | SCR-O06 |
| Related API | `POST /api/v1/products/{product_id}/content-drafts` |
| Related data entity | Product, AgentRun |
| Related agent workflow | WF-04 |
| Business objective | BO-04 |
| Journey stage | OJ-09 |
| Test case | TC-039 |

### FR-040 Cost and quota governance
| Attribute | Value |
|---|---|
| Description | Per-provider and per-run budgets (calls, tokens, IDR estimate); run halts at budget; unknown pricing is shown as unknown. |
| User/business need | Rp0-first enforcement. |
| Priority (MoSCoW) | Must |
| Release | MVP-1 |
| Dependencies | FR-021 |
| Acceptance criteria | AC-046 |
| Verification method | Graph unit test |
| Related UI screen | SCR-O21, SCR-O15 |
| Related API | `GET /api/v1/providers/usage` |
| Related data entity | Provider, ProviderUsage, AgentRun |
| Related agent workflow | WF-01..WF-08 |
| Business objective | BO-05 |
| Journey stage | OJ-03 |
| Test case | TC-040 |

---

## Source references

Internal reasoning and repository content only; no external claim is made.

## Related documents

- [05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)
- [00_FOUNDATION/TRACEABILITY_MATRIX.md](../00_FOUNDATION/TRACEABILITY_MATRIX.md)
- [15_API_CONTRACTS/API_OVERVIEW.md](../15_API_CONTRACTS/API_OVERVIEW.md)

## Related requirements

FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, FR-025, FR-026, FR-027, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, FR-036, FR-037, FR-038, FR-039, FR-040

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
