# ZOVRENA Master Blueprint

| Field | Value |
|---|---|
| Document ID | ZOV-MB-001 |
| Version | 1.0 |
| Status | Draft - Proposed (not approved) |
| Owner role | Chief Product Officer |
| Last updated | 2026-12-02 |
| Approval status | Pending owner review |

> Documentation-first artifact. Nothing in this document is deployed implementation unless the Repository Audit marks it VERIFIED.

**Single source of truth** for ZOVRENA product design, engineering, agent orchestration, provider integrations and business operations. Documentation-first: DOCUMENT FIRST - VALIDATE SECOND - OWNER APPROVAL THIRD - IMPLEMENTATION AFTER APPROVAL.

## 1. Identity (locked)
ZOVRENA, physical multi-category commerce under VORLANT; domain zovrena.biz.id (owner-reported); Indonesia first. -> ADR-001

## 2. Approved / locked decisions
| Decision | Status | Record |
|---|---|---|
| Brand & parent | Locked | ADR-001 |
| Commerce-first, software internal | Locked | ADR-002 |
| Python-first | Locked | ADR-003 |
| Cloudflare-first, manual deploy, no CI/CD | Locked | ADR-004 |
| LangGraph sole orchestrator | Locked (runtime placement pending spike) | ADR-005 |
| LangChain supporting only | Locked | ADR-006 |
| Human approval for sensitive actions | Locked | ADR-008 |
| Rp0-first | Locked | ADR-009 |
| Provider abstraction, mock-first | Implemented in code | ADR-012 |

## 3. Key proposals awaiting owner approval
| Proposal | Record |
|---|---|
| Start with local supplier-fulfilled, marketplace-first + owned storefront | 01_BRAND_BUSINESS/BUSINESS_MODEL.md, ADR-002 |
| North Star = Weekly Profitable Fulfilled Orders (PFO) | 02_PRODUCT_STRATEGY/NORTH_STAR.md |
| Release sequence MVP-1 Ops core -> MVP-2 Storefront -> Pilot | 02_PRODUCT_STRATEGY/MVP_DEFINITION.md |
| D1 (core + separate agent-state DB), R2 media | ADR-007 |
| Modular monolith in one Python Worker | ADR-010 |
| Store/ops separation; server-rendered store + SPA ops | ADR-011, 09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md |

## 4. System at a glance
```mermaid
flowchart LR
  C([Customers]) --> ST[Store] --> API[zovrena-api Python Worker]
  O([Owner/Operators]) --> OPS[Ops console] --> API
  API --> D1[(D1 core)] & AS[(D1 agent state)] & R2[(R2 media)]
  API --> LG[LangGraph WF-01..05 - async, checkpointed]
  LG -->|interrupt| AP[Human approvals]
  LG -.mock by default.-> PR[Providers]
```

## 5. Primary agent workflow (WF-01)
Request -> Validation -> Planning -> Evidence -> Evidence validation -> Product evaluation -> Supplier evaluation -> Margin (deterministic) -> Recommendation -> **Human approval (interrupt)** -> Approved product readiness. -> 12_LANGGRAPH/GRAPH_DESIGN.md

## 6. Biggest risks / blockers
LangGraph CPU/startup on Workers Free (TR-01), unvalidated categories and suppliers (BR-01/02), legal/payment readiness (BL-06/07). -> 21_ROADMAP/RISKS_AND_BLOCKERS.md

## 7. Pre-existing documents (preserved)
[ARCHITECTURE](ARCHITECTURE.md), [BRAND_IDENTITY](BRAND_IDENTITY.md), [CLERK_INTEGRATION](CLERK_INTEGRATION.md), [PROVIDER_POLICY](PROVIDER_POLICY.md), [ROADMAP](ROADMAP.md), [RUNTIME_COMPATIBILITY](RUNTIME_COMPATIBILITY.md), [SECURITY_AND_APPROVALS](SECURITY_AND_APPROVALS.md).

## 8. Document map
### 00_FOUNDATION
Audit, constraints, glossary, evidence, traceability.

[Repository Audit](00_FOUNDATION/REPOSITORY_AUDIT.md), [Project Overview](00_FOUNDATION/PROJECT_OVERVIEW.md), [Project Audit (business & documentation)](00_FOUNDATION/PROJECT_AUDIT.md), [Documentation Standards](00_FOUNDATION/DOCUMENTATION_STANDARDS.md), [Glossary](00_FOUNDATION/GLOSSARY.md), [Assumptions and Open Questions](00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md), [Project Constraints](00_FOUNDATION/PROJECT_CONSTRAINTS.md), [Stakeholder and Approval Model](00_FOUNDATION/STAKEHOLDER_AND_APPROVAL_MODEL.md), [Source and Evidence Register](00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md), [Traceability Matrix](00_FOUNDATION/TRACEABILITY_MATRIX.md), [Documentation Completeness Report](00_FOUNDATION/DOCUMENTATION_COMPLETENESS.md)

### 01_BRAND_BUSINESS
Brand, business model, fulfillment, suppliers, risks.

[Brand Identity](01_BRAND_BUSINESS/BRAND_IDENTITY.md), [Brand Positioning](01_BRAND_BUSINESS/BRAND_POSITIONING.md), [Brand Architecture](01_BRAND_BUSINESS/BRAND_ARCHITECTURE.md), [Brand Voice and Tone](01_BRAND_BUSINESS/BRAND_VOICE_AND_TONE.md), [Business Vision](01_BRAND_BUSINESS/BUSINESS_VISION.md), [Business Model and Model Comparison](01_BRAND_BUSINESS/BUSINESS_MODEL.md), [Revenue Model and Unit Economics](01_BRAND_BUSINESS/REVENUE_MODEL.md), [Commerce Operating Model](01_BRAND_BUSINESS/COMMERCE_OPERATING_MODEL.md), [Fulfillment Strategy](01_BRAND_BUSINESS/FULFILLMENT_STRATEGY.md), [Supplier Strategy](01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md), [Business Risk Register](01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md), [Business Assumptions](01_BRAND_BUSINESS/BUSINESS_ASSUMPTIONS.md)

### 02_PRODUCT_STRATEGY
North Star (Weekly PFO), vision, scope, MVP.

[North Star Metric](02_PRODUCT_STRATEGY/NORTH_STAR.md), [Product Vision](02_PRODUCT_STRATEGY/PRODUCT_VISION.md), [Product Strategy](02_PRODUCT_STRATEGY/PRODUCT_STRATEGY.md), [Product Principles](02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md), [Product Scope](02_PRODUCT_STRATEGY/PRODUCT_SCOPE.md), [Product (SKU) Lifecycle](02_PRODUCT_STRATEGY/PRODUCT_LIFECYCLE.md), [Product Portfolio Strategy](02_PRODUCT_STRATEGY/PRODUCT_PORTFOLIO_STRATEGY.md), [Category Strategy](02_PRODUCT_STRATEGY/CATEGORY_STRATEGY.md), [Product Differentiation](02_PRODUCT_STRATEGY/PRODUCT_DIFFERENTIATION.md), [Success Metrics](02_PRODUCT_STRATEGY/SUCCESS_METRICS.md), [Product Prioritization Method](02_PRODUCT_STRATEGY/PRODUCT_PRIORITIZATION.md), [MVP Definition](02_PRODUCT_STRATEGY/MVP_DEFINITION.md)

### 03_MARKET_RESEARCH
Methodology, verified macro facts, research plans.

[Research Methodology](03_MARKET_RESEARCH/RESEARCH_METHODOLOGY.md), [Market Overview](03_MARKET_RESEARCH/MARKET_OVERVIEW.md), [Indonesia E-commerce Landscape](03_MARKET_RESEARCH/INDONESIA_ECOMMERCE_LANDSCAPE.md), [Customer Demand Research Plan](03_MARKET_RESEARCH/CUSTOMER_DEMAND_RESEARCH.md), [Category Opportunity Analysis](03_MARKET_RESEARCH/CATEGORY_OPPORTUNITY_ANALYSIS.md), [Competitor Analysis](03_MARKET_RESEARCH/COMPETITOR_ANALYSIS.md), [Competitor Benchmark Template](03_MARKET_RESEARCH/COMPETITOR_BENCHMARK.md), [Product Opportunity Framework (SKU level)](03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md), [Supplier Market Research Plan](03_MARKET_RESEARCH/SUPPLIER_MARKET_RESEARCH.md), [Market Entry Strategy](03_MARKET_RESEARCH/MARKET_ENTRY_STRATEGY.md)

### 04_CUSTOMER_EXPERIENCE
Personas (hypotheses), 13-stage customer and operator journeys.

[Customer Personas (Hypotheses)](04_CUSTOMER_EXPERIENCE/CUSTOMER_PERSONAS.md), [Internal User Personas (Operators)](04_CUSTOMER_EXPERIENCE/USER_PERSONAS.md), [Customer Segmentation](04_CUSTOMER_EXPERIENCE/CUSTOMER_SEGMENTATION.md), [Customer Journey (13 stages)](04_CUSTOMER_EXPERIENCE/CUSTOMER_JOURNEY.md), [Internal Operator Journey (13 stages)](04_CUSTOMER_EXPERIENCE/USER_JOURNEY.md), [Customer Lifecycle](04_CUSTOMER_EXPERIENCE/CUSTOMER_LIFECYCLE.md), [Onboarding Strategy](04_CUSTOMER_EXPERIENCE/ONBOARDING_STRATEGY.md), [Onboarding Flows](04_CUSTOMER_EXPERIENCE/ONBOARDING_FLOWS.md), [Purchase Journey (detailed)](04_CUSTOMER_EXPERIENCE/PURCHASE_JOURNEY.md), [Post-Purchase Experience](04_CUSTOMER_EXPERIENCE/POST_PURCHASE_EXPERIENCE.md), [Retention Strategy](04_CUSTOMER_EXPERIENCE/RETENTION_STRATEGY.md), [Customer Support Journey](04_CUSTOMER_EXPERIENCE/CUSTOMER_SUPPORT_JOURNEY.md), [Trust and Safety Experience](04_CUSTOMER_EXPERIENCE/TRUST_AND_SAFETY_EXPERIENCE.md), [Service Blueprint](04_CUSTOMER_EXPERIENCE/SERVICE_BLUEPRINT.md)

### 05_PRODUCT_REQUIREMENTS
PRD, 40 FRs, 18 NFRs, ACs, business rules.

[Product Requirements Document](05_PRODUCT_REQUIREMENTS/PRD.md), [Functional Requirements](05_PRODUCT_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md), [Non-Functional Requirements](05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md), [User Stories](05_PRODUCT_REQUIREMENTS/USER_STORIES.md), [Use Cases](05_PRODUCT_REQUIREMENTS/USE_CASES.md), [Acceptance Criteria](05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md), [Business Rules](05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md), [MVP Requirements](05_PRODUCT_REQUIREMENTS/MVP_REQUIREMENTS.md), [Release Criteria](05_PRODUCT_REQUIREMENTS/RELEASE_CRITERIA.md), [Feature Prioritization (MoSCoW)](05_PRODUCT_REQUIREMENTS/FEATURE_PRIORITIZATION.md), [Edge Cases](05_PRODUCT_REQUIREMENTS/EDGE_CASES.md), [Error and Recovery Requirements](05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md)

### 06_UX_UI_DESIGN
IA, flows, 39 screen specs, design system.

[UX Strategy](06_UX_UI_DESIGN/UX_STRATEGY.md), [Information Architecture](06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md), [Sitemap](06_UX_UI_DESIGN/SITEMAP.md), [Navigation Model](06_UX_UI_DESIGN/NAVIGATION_MODEL.md), [User Flow Catalog](06_UX_UI_DESIGN/USER_FLOW_CATALOG.md), [UX Flows (detailed)](06_UX_UI_DESIGN/UX_FLOWS.md), [UI/UX Screen Specification](06_UX_UI_DESIGN/UI_UX_SPECIFICATION.md), [Wireframe Specifications](06_UX_UI_DESIGN/WIREFRAME_SPECIFICATIONS.md), [Design Direction (proposal)](06_UX_UI_DESIGN/DESIGN_DIRECTION.md), [Design System](06_UX_UI_DESIGN/DESIGN_SYSTEM.md), [Color Tokens (proposal)](06_UX_UI_DESIGN/COLOR_TOKENS.md), [Typography](06_UX_UI_DESIGN/TYPOGRAPHY.md), [Spacing and Layout](06_UX_UI_DESIGN/SPACING_AND_LAYOUT.md), [Component Library](06_UX_UI_DESIGN/COMPONENT_LIBRARY.md), [Interaction Patterns](06_UX_UI_DESIGN/INTERACTION_PATTERNS.md), [Form Design](06_UX_UI_DESIGN/FORM_DESIGN.md), [Table and Data Display](06_UX_UI_DESIGN/TABLE_AND_DATA_DISPLAY.md), [Empty, Loading and Error States](06_UX_UI_DESIGN/EMPTY_LOADING_ERROR_STATES.md), [Responsive Design](06_UX_UI_DESIGN/RESPONSIVE_DESIGN.md), [Accessibility](06_UX_UI_DESIGN/ACCESSIBILITY.md), [Content and Microcopy](06_UX_UI_DESIGN/CONTENT_AND_MICROCOPY.md), [Usability Test Plan](06_UX_UI_DESIGN/USABILITY_TEST_PLAN.md)

### 07_SYSTEM_ARCHITECTURE
C4, stack, runtime compatibility, risks.

[System Overview](07_SYSTEM_ARCHITECTURE/SYSTEM_OVERVIEW.md), [System Context](07_SYSTEM_ARCHITECTURE/SYSTEM_CONTEXT.md), [System Components](07_SYSTEM_ARCHITECTURE/SYSTEM_COMPONENTS.md), [System Boundaries](07_SYSTEM_ARCHITECTURE/SYSTEM_BOUNDARIES.md), [Architecture Principles](07_SYSTEM_ARCHITECTURE/ARCHITECTURE_PRINCIPLES.md), [Technology Stack](07_SYSTEM_ARCHITECTURE/TECH_STACK.md), [Architecture Decisions Summary](07_SYSTEM_ARCHITECTURE/ARCHITECTURE_DECISIONS.md), [Runtime Compatibility (system level)](07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md), [Environment Strategy](07_SYSTEM_ARCHITECTURE/ENVIRONMENT_STRATEGY.md), [Scalability Strategy](07_SYSTEM_ARCHITECTURE/SCALABILITY_STRATEGY.md), [Resilience Strategy](07_SYSTEM_ARCHITECTURE/RESILIENCE_STRATEGY.md), [System Dependencies](07_SYSTEM_ARCHITECTURE/SYSTEM_DEPENDENCIES.md), [Technical Risk Register](07_SYSTEM_ARCHITECTURE/TECHNICAL_RISK_REGISTER.md)

### 08_BACKEND_ARCHITECTURE
Modules, auth, idempotency, transactions.

[Backend Overview](08_BACKEND_ARCHITECTURE/BACKEND_OVERVIEW.md), [Service (Module) Boundaries](08_BACKEND_ARCHITECTURE/SERVICE_BOUNDARIES.md), [Domain Model](08_BACKEND_ARCHITECTURE/DOMAIN_MODEL.md), [Module Structure (proposed)](08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md), [Application Layers](08_BACKEND_ARCHITECTURE/APPLICATION_LAYERS.md), [Business Logic](08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md), [Authentication](08_BACKEND_ARCHITECTURE/AUTHENTICATION.md), [Authorization](08_BACKEND_ARCHITECTURE/AUTHORIZATION.md), [Background Processing](08_BACKEND_ARCHITECTURE/BACKGROUND_PROCESSING.md), [Domain Event Model](08_BACKEND_ARCHITECTURE/EVENT_MODEL.md), [Error Handling](08_BACKEND_ARCHITECTURE/ERROR_HANDLING.md), [Logging and Observability](08_BACKEND_ARCHITECTURE/LOGGING_AND_OBSERVABILITY.md), [Idempotency](08_BACKEND_ARCHITECTURE/IDEMPOTENCY.md), [Transaction Strategy](08_BACKEND_ARCHITECTURE/TRANSACTION_STRATEGY.md), [Backend Security](08_BACKEND_ARCHITECTURE/BACKEND_SECURITY.md)

### 09_FRONTEND_ARCHITECTURE
Stack evaluation and structure.

[Frontend Overview](09_FRONTEND_ARCHITECTURE/FRONTEND_OVERVIEW.md), [Frontend Stack Evaluation](09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md), [Application Structure (proposed)](09_FRONTEND_ARCHITECTURE/APPLICATION_STRUCTURE.md), [Routing Strategy](09_FRONTEND_ARCHITECTURE/ROUTING_STRATEGY.md), [State Management](09_FRONTEND_ARCHITECTURE/STATE_MANAGEMENT.md), [API Client Strategy](09_FRONTEND_ARCHITECTURE/API_CLIENT_STRATEGY.md), [Authentication UI](09_FRONTEND_ARCHITECTURE/AUTHENTICATION_UI.md), [Component Architecture](09_FRONTEND_ARCHITECTURE/COMPONENT_ARCHITECTURE.md), [Form and Validation](09_FRONTEND_ARCHITECTURE/FORM_AND_VALIDATION.md), [Error and Loading Handling](09_FRONTEND_ARCHITECTURE/ERROR_AND_LOADING_HANDLING.md), [Frontend Security](09_FRONTEND_ARCHITECTURE/FRONTEND_SECURITY.md), [Performance Strategy](09_FRONTEND_ARCHITECTURE/PERFORMANCE_STRATEGY.md)

### 10_DATA_ARCHITECTURE
ERD, schema (existing + proposed), D1/R2.

[Data Architecture](10_DATA_ARCHITECTURE/DATA_ARCHITECTURE.md), [Entity Relationship Model](10_DATA_ARCHITECTURE/ENTITY_RELATIONSHIP_MODEL.md), [Database Schema](10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md), [Data Dictionary](10_DATA_ARCHITECTURE/DATA_DICTIONARY.md), [D1 Architecture](10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md), [R2 Storage Strategy](10_DATA_ARCHITECTURE/R2_STORAGE_STRATEGY.md), [Migration Strategy](10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md), [Seed and Fixture Policy](10_DATA_ARCHITECTURE/SEED_AND_FIXTURE_POLICY.md), [Data Validation](10_DATA_ARCHITECTURE/DATA_VALIDATION.md), [Data Retention](10_DATA_ARCHITECTURE/DATA_RETENTION.md), [Backup and Recovery](10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md), [Data Access Control](10_DATA_ARCHITECTURE/DATA_ACCESS_CONTROL.md)

### 11_AGENTIC_AI
Workflow catalog, HITL, permissions, cost.

[Agentic System Overview](11_AGENTIC_AI/AGENTIC_SYSTEM_OVERVIEW.md), [Agentic Principles](11_AGENTIC_AI/AGENTIC_PRINCIPLES.md), [Agent Roles and Responsibilities](11_AGENTIC_AI/AGENT_ROLES_AND_RESPONSIBILITIES.md), [Agent (Workflow) Registry](11_AGENTIC_AI/AGENT_REGISTRY.md), [Agent Run Lifecycle](11_AGENTIC_AI/AGENT_LIFECYCLE.md), [Agent Coordination](11_AGENTIC_AI/AGENT_COORDINATION.md), [Workflow Catalog](11_AGENTIC_AI/WORKFLOW_CATALOG.md), [Tool Registry](11_AGENTIC_AI/TOOL_REGISTRY.md), [Agent State Management](11_AGENTIC_AI/STATE_MANAGEMENT.md), [Memory Strategy](11_AGENTIC_AI/MEMORY_STRATEGY.md), [Checkpointing Strategy](11_AGENTIC_AI/CHECKPOINTING_STRATEGY.md), [Human in the Loop](11_AGENTIC_AI/HUMAN_IN_THE_LOOP.md), [Agent Permission Model](11_AGENTIC_AI/AGENT_PERMISSION_MODEL.md), [Agent Failure Handling](11_AGENTIC_AI/AGENT_FAILURE_HANDLING.md), [Agent Evaluation](11_AGENTIC_AI/AGENT_EVALUATION.md), [Agent Cost Governance](11_AGENTIC_AI/AGENT_COST_GOVERNANCE.md), [Agent Observability](11_AGENTIC_AI/AGENT_OBSERVABILITY.md)

### 12_LANGGRAPH
WF-01 graph, state, nodes, interrupts, checkpoints.

[LangGraph Overview](12_LANGGRAPH/LANGGRAPH_OVERVIEW.md), [Graph Design - WF-01 Product Research](12_LANGGRAPH/GRAPH_DESIGN.md), [State Schema](12_LANGGRAPH/STATE_SCHEMA.md), [Node Catalog](12_LANGGRAPH/NODE_CATALOG.md), [Edge and Routing Rules](12_LANGGRAPH/EDGE_AND_ROUTING_RULES.md), [Subgraph Strategy](12_LANGGRAPH/SUBGRAPH_STRATEGY.md), [Checkpointing](12_LANGGRAPH/CHECKPOINTING.md), [Interrupt and Resume](12_LANGGRAPH/INTERRUPT_AND_RESUME.md), [Human Approval Integration](12_LANGGRAPH/HUMAN_APPROVAL_INTEGRATION.md), [Error and Retry Policy](12_LANGGRAPH/ERROR_AND_RETRY_POLICY.md), [Graph Testing](12_LANGGRAPH/GRAPH_TESTING.md), [LangGraph Runtime Compatibility](12_LANGGRAPH/RUNTIME_COMPATIBILITY.md), [LangGraph Security](12_LANGGRAPH/LANGGRAPH_SECURITY.md)

### 13_LANGCHAIN
Role boundary, model integration, compatibility.

[LangChain Overview](13_LANGCHAIN/LANGCHAIN_OVERVIEW.md), [LangChain Role Boundary](13_LANGCHAIN/LANGCHAIN_ROLE_BOUNDARY.md), [Model Integration](13_LANGCHAIN/MODEL_INTEGRATION.md), [Tool Integration](13_LANGCHAIN/TOOL_INTEGRATION.md), [Structured Output](13_LANGCHAIN/STRUCTURED_OUTPUT.md), [Prompt Management](13_LANGCHAIN/PROMPT_MANAGEMENT.md), [Provider Adapters (LangChain side)](13_LANGCHAIN/PROVIDER_ADAPTERS.md), [LangChain Security](13_LANGCHAIN/LANGCHAIN_SECURITY.md), [LangChain Testing](13_LANGCHAIN/LANGCHAIN_TESTING.md), [LangChain/LangGraph Compatibility Matrix](13_LANGCHAIN/COMPATIBILITY_MATRIX.md)

### 14_PROVIDER_INTEGRATION
Registry, contracts, payments, cost policy.

[Provider Integration Overview](14_PROVIDER_INTEGRATION/PROVIDER_INTEGRATION_OVERVIEW.md), [Provider Registry](14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md), [Provider Interface Contracts](14_PROVIDER_INTEGRATION/PROVIDER_INTERFACE_CONTRACTS.md), [AI Model Providers](14_PROVIDER_INTEGRATION/AI_MODEL_PROVIDERS.md), [Research Data Providers](14_PROVIDER_INTEGRATION/RESEARCH_DATA_PROVIDERS.md), [Product Data Providers](14_PROVIDER_INTEGRATION/PRODUCT_DATA_PROVIDERS.md), [Supplier Data Providers](14_PROVIDER_INTEGRATION/SUPPLIER_DATA_PROVIDERS.md), [Image Generation Providers](14_PROVIDER_INTEGRATION/IMAGE_GENERATION_PROVIDERS.md), [Video Generation Providers](14_PROVIDER_INTEGRATION/VIDEO_GENERATION_PROVIDERS.md), [Payment Integration](14_PROVIDER_INTEGRATION/PAYMENT_INTEGRATION.md), [Shipping Integration](14_PROVIDER_INTEGRATION/SHIPPING_INTEGRATION.md), [Marketplace Integration](14_PROVIDER_INTEGRATION/MARKETPLACE_INTEGRATION.md), [Notification Integration](14_PROVIDER_INTEGRATION/NOTIFICATION_INTEGRATION.md), [Provider Security](14_PROVIDER_INTEGRATION/PROVIDER_SECURITY.md), [Provider Cost Policy](14_PROVIDER_INTEGRATION/PROVIDER_COST_POLICY.md), [Provider Fallback](14_PROVIDER_INTEGRATION/PROVIDER_FALLBACK.md), [Provider Compatibility Matrix](14_PROVIDER_INTEGRATION/PROVIDER_COMPATIBILITY_MATRIX.md)

### 15_API_CONTRACTS
Endpoints with payloads (none implemented except health/meta).

[API Overview](15_API_CONTRACTS/API_OVERVIEW.md), [API Versioning](15_API_CONTRACTS/API_VERSIONING.md), [API Authentication](15_API_CONTRACTS/API_AUTHENTICATION.md), [API Error Model](15_API_CONTRACTS/API_ERROR_MODEL.md), [Product API](15_API_CONTRACTS/PRODUCT_API.md), [Category API](15_API_CONTRACTS/CATEGORY_API.md), [Supplier API](15_API_CONTRACTS/SUPPLIER_API.md), [Research API](15_API_CONTRACTS/RESEARCH_API.md), [Pricing API](15_API_CONTRACTS/PRICING_API.md), [Order and Storefront API](15_API_CONTRACTS/ORDER_API.md), [Agent Run API](15_API_CONTRACTS/AGENT_RUN_API.md), [Approval API](15_API_CONTRACTS/APPROVAL_API.md), [Provider API](15_API_CONTRACTS/PROVIDER_API.md), [Admin, Workspace, Audit and Analytics API](15_API_CONTRACTS/ADMIN_API.md), [OpenAPI Strategy](15_API_CONTRACTS/OPENAPI_STRATEGY.md)

### 16_SECURITY_GOVERNANCE
Threat model, RBAC matrix, privacy, approvals.

[Security Architecture](16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md), [Threat Model (STRIDE)](16_SECURITY_GOVERNANCE/THREAT_MODEL.md), [Authentication and Authorization](16_SECURITY_GOVERNANCE/AUTHENTICATION_AND_AUTHORIZATION.md), [Role Permission Matrix](16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md), [Tenant Isolation](16_SECURITY_GOVERNANCE/TENANT_ISOLATION.md), [Secret Management](16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md), [Data Privacy (UU PDP)](16_SECURITY_GOVERNANCE/DATA_PRIVACY.md), [Audit Logging](16_SECURITY_GOVERNANCE/AUDIT_LOGGING.md), [AI Safety and Guardrails](16_SECURITY_GOVERNANCE/AI_SAFETY_AND_GUARDRAILS.md), [Human Approval Policy](16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md), [External Action Policy](16_SECURITY_GOVERNANCE/EXTERNAL_ACTION_POLICY.md), [Incident Response](16_SECURITY_GOVERNANCE/INCIDENT_RESPONSE.md), [Production Change Policy](16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md)

### 17_INFRASTRUCTURE_DEPLOYMENT
Cloudflare BYOK, wrangler, environments, quotas.

[Cloudflare Architecture](17_INFRASTRUCTURE_DEPLOYMENT/CLOUDFLARE_ARCHITECTURE.md), [Python Workers Runtime](17_INFRASTRUCTURE_DEPLOYMENT/PYTHON_WORKERS_RUNTIME.md), [Workers Configuration (proposed)](17_INFRASTRUCTURE_DEPLOYMENT/WORKERS_CONFIGURATION.md), [D1 Deployment](17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md), [R2 Deployment](17_INFRASTRUCTURE_DEPLOYMENT/R2_DEPLOYMENT.md), [Environment Configuration](17_INFRASTRUCTURE_DEPLOYMENT/ENVIRONMENT_CONFIGURATION.md), [Secrets and Bindings](17_INFRASTRUCTURE_DEPLOYMENT/SECRETS_AND_BINDINGS.md), [Domain and DNS](17_INFRASTRUCTURE_DEPLOYMENT/DOMAIN_AND_DNS.md), [SSL/TLS](17_INFRASTRUCTURE_DEPLOYMENT/SSL_TLS.md), [Development (local) Workflow](17_INFRASTRUCTURE_DEPLOYMENT/DEVELOPMENT_DEPLOYMENT.md), [Staging Deployment (manual)](17_INFRASTRUCTURE_DEPLOYMENT/STAGING_DEPLOYMENT.md), [Production Deployment (manual, BYOK)](17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md), [Rollback Strategy](17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md), [Cost and Quota Governance](17_INFRASTRUCTURE_DEPLOYMENT/COST_AND_QUOTA_GOVERNANCE.md)

### 18_TESTING_QUALITY
Test strategy and quality gates.

[Test Strategy](18_TESTING_QUALITY/TEST_STRATEGY.md), [Unit Testing](18_TESTING_QUALITY/UNIT_TESTING.md), [Integration Testing](18_TESTING_QUALITY/INTEGRATION_TESTING.md), [API Testing](18_TESTING_QUALITY/API_TESTING.md), [Agent Workflow Testing](18_TESTING_QUALITY/AGENT_WORKFLOW_TESTING.md), [Security Testing](18_TESTING_QUALITY/SECURITY_TESTING.md), [UI/UX Testing](18_TESTING_QUALITY/UI_UX_TESTING.md), [End-to-End Testing](18_TESTING_QUALITY/END_TO_END_TESTING.md), [Performance Testing](18_TESTING_QUALITY/PERFORMANCE_TESTING.md), [Acceptance Testing](18_TESTING_QUALITY/ACCEPTANCE_TESTING.md), [Release Quality Gate](18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md)

### 19_ANALYTICS_METRICS
KPI definitions and event taxonomy.

[Analytics Architecture](19_ANALYTICS_METRICS/ANALYTICS_ARCHITECTURE.md), [Business KPI Framework](19_ANALYTICS_METRICS/BUSINESS_KPI_FRAMEWORK.md), [Commerce Metrics](19_ANALYTICS_METRICS/COMMERCE_METRICS.md), [Customer Metrics](19_ANALYTICS_METRICS/CUSTOMER_METRICS.md), [Product Metrics](19_ANALYTICS_METRICS/PRODUCT_METRICS.md), [Supplier Metrics](19_ANALYTICS_METRICS/SUPPLIER_METRICS.md), [Agent Metrics](19_ANALYTICS_METRICS/AGENT_METRICS.md), [Funnel Analysis](19_ANALYTICS_METRICS/FUNNEL_ANALYSIS.md), [Event Taxonomy](19_ANALYTICS_METRICS/EVENT_TAXONOMY.md), [Dashboard Requirements](19_ANALYTICS_METRICS/DASHBOARD_REQUIREMENTS.md)

### 20_OPERATIONS
Human responsibilities and runbooks.

[Commerce Operations](20_OPERATIONS/COMMERCE_OPERATIONS.md), [Product Operations](20_OPERATIONS/PRODUCT_OPERATIONS.md), [Supplier Operations](20_OPERATIONS/SUPPLIER_OPERATIONS.md), [Order Operations](20_OPERATIONS/ORDER_OPERATIONS.md), [Fulfillment Operations](20_OPERATIONS/FULFILLMENT_OPERATIONS.md), [Customer Support Operations](20_OPERATIONS/CUSTOMER_SUPPORT_OPERATIONS.md), [Refund and Return Operations](20_OPERATIONS/REFUND_AND_RETURN_OPERATIONS.md), [Incident Operations](20_OPERATIONS/INCIDENT_OPERATIONS.md), [Admin Operations](20_OPERATIONS/ADMIN_OPERATIONS.md), [Owner Control Playbook](20_OPERATIONS/OWNER_CONTROL_PLAYBOOK.md)

### 21_ROADMAP
Phases, dependencies, go-live readiness.

[Product Roadmap](21_ROADMAP/PRODUCT_ROADMAP.md), [Technical Roadmap](21_ROADMAP/TECHNICAL_ROADMAP.md), [MVP Roadmap](21_ROADMAP/MVP_ROADMAP.md), [Phase Dependencies](21_ROADMAP/PHASE_DEPENDENCIES.md), [Implementation Sequence](21_ROADMAP/IMPLEMENTATION_SEQUENCE.md), [Risks and Blockers](21_ROADMAP/RISKS_AND_BLOCKERS.md), [Go-Live Readiness Checklist](21_ROADMAP/GO_LIVE_READINESS.md)

### 22_DECISION_RECORDS
ADR-001..012.

[ADR Template](22_DECISION_RECORDS/ADR_TEMPLATE.md), [ADR-001 Brand identity and parent relationship](22_DECISION_RECORDS/ADR-001-brand-identity.md), [ADR-002 Commerce-first business direction](22_DECISION_RECORDS/ADR-002-commerce-first.md), [ADR-003 Python-first architecture](22_DECISION_RECORDS/ADR-003-python-first.md), [ADR-004 Cloudflare-first infrastructure](22_DECISION_RECORDS/ADR-004-cloudflare-first.md), [ADR-005 LangGraph as primary orchestration](22_DECISION_RECORDS/ADR-005-langgraph-orchestration.md), [ADR-006 LangChain as supporting integration layer](22_DECISION_RECORDS/ADR-006-langchain-supporting.md), [ADR-007 D1 database direction](22_DECISION_RECORDS/ADR-007-d1-database.md), [ADR-008 Human approval policy](22_DECISION_RECORDS/ADR-008-human-approval.md), [ADR-009 Rp0-first resource policy](22_DECISION_RECORDS/ADR-009-rp0-first.md), [ADR-010 Modular monolith vs distributed](22_DECISION_RECORDS/ADR-010-modular-monolith.md), [ADR-011 Customer and operator experience separation](22_DECISION_RECORDS/ADR-011-experience-separation.md), [ADR-012 Provider abstraction and mock-first integration](22_DECISION_RECORDS/ADR-012-provider-abstraction.md)

### 23_IMPLEMENTATION_HANDOFF
Master prompt and plans (prepared, not executed).

[Engineering Handoff](23_IMPLEMENTATION_HANDOFF/ENGINEERING_HANDOFF.md), [Implementation Master Prompt (prepared, not executed)](23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_MASTER_PROMPT.md), [Backend Implementation Plan](23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md), [Frontend Implementation Plan](23_IMPLEMENTATION_HANDOFF/FRONTEND_IMPLEMENTATION_PLAN.md), [Agent Implementation Plan](23_IMPLEMENTATION_HANDOFF/AGENT_IMPLEMENTATION_PLAN.md), [Database Implementation Plan](23_IMPLEMENTATION_HANDOFF/DATABASE_IMPLEMENTATION_PLAN.md), [Integration Implementation Plan](23_IMPLEMENTATION_HANDOFF/INTEGRATION_IMPLEMENTATION_PLAN.md), [QA Execution Plan](23_IMPLEMENTATION_HANDOFF/QA_EXECUTION_PLAN.md), [Implementation Acceptance Matrix](23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md)

---

## Source references

| ID | Source | Evidence |
|---|---|---|
| SRC-001 | [Cloudflare Docs - Python Workers](https://developers.cloudflare.com/workers/languages/python/) | VERIFIED |
| SRC-003 | [Cloudflare Blog - Python Workers are now generally available](https://blog.cloudflare.com/python-workers-ga/) | VERIFIED |
| SRC-004 | [Cloudflare Docs - Workers limits](https://developers.cloudflare.com/workers/platform/limits/) | VERIFIED |
| SRC-008 | [GitHub - langgraph-checkpoint-cloudflare-d1 README](https://github.com/cloudflare/langchain-cloudflare/tree/main/libs/langgraph-checkpoint-cloudflare-d1) | VERIFIED |
| SRC-009 | [LangChain Docs - LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | VERIFIED |
| SRC-016 | [ZOVRENA repository (commit 6db89b6)](https://github.com/Sparkmind-obp-off/zovrena) | VERIFIED |

Access date for all external sources: 2026-12-02. Full register: [SOURCE_AND_EVIDENCE_REGISTER](00_FOUNDATION/SOURCE_AND_EVIDENCE_REGISTER.md).

## Related documents

- [00_FOUNDATION/DOCUMENTATION_INDEX.md](00_FOUNDATION/DOCUMENTATION_INDEX.md)
- [00_FOUNDATION/TRACEABILITY_MATRIX.md](00_FOUNDATION/TRACEABILITY_MATRIX.md)
- [23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_MASTER_PROMPT.md](23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_MASTER_PROMPT.md)

## Related requirements

None directly; see the Traceability Matrix.

## Open questions

- None recorded for this document. Global list: 00_FOUNDATION/ASSUMPTIONS_AND_OPEN_QUESTIONS.md
