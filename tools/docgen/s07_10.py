from lib import doc, tbl, ul, ol
from data import ENTITIES, FRS

S = "07_SYSTEM_ARCHITECTURE/"
BE = "08_BACKEND_ARCHITECTURE/"
FE = "09_FRONTEND_ARCHITECTURE/"
DA = "10_DATA_ARCHITECTURE/"
CTA, CFA, BEA, FEA, DBA, PY, SEC = "Chief Technology Architect", "Cloudflare Solutions Architect", "Backend Architect", "Frontend Architect", "Database Architect", "Principal Python Engineer", "Security Architect"

MODULES = [
    ("identity", "Users, workspaces, memberships, roles, permissions", "Workspace, User, Role, Permission", "security/auth.py (existing)"),
    ("catalog", "Categories, products, variants, media, lifecycle", "Category, Product, ProductVariant, ProductMedia", "-"),
    ("research", "Research requests, evidence, scoring records", "ProductResearch, ResearchEvidence", "agents/product_research.py (mock, existing)"),
    ("suppliers", "Suppliers, qualifications, offers, inventory snapshots", "Supplier, SupplierQualification, SupplierProduct, InventorySnapshot", "-"),
    ("pricing", "Margin calculation, prices, cost components, price changes", "Price, Cost", "commerce/margin.py (existing)"),
    ("orders", "Carts, checkout, orders, payment references", "Cart, Order, OrderItem, PaymentReference", "-"),
    ("customers", "Customer profiles, addresses, consent, deletion", "Customer, Address", "-"),
    ("fulfillment", "Supplier handoff, tracking, exceptions", "Fulfillment", "-"),
    ("support", "Tickets, return requests", "SupportTicket, ReturnRequest", "-"),
    ("agents", "LangGraph graphs, nodes, runs, budgets", "AgentRun, AgentState", "-"),
    ("approvals", "Approval requests, decisions, policy", "Approval", "-"),
    ("providers", "Provider registry, adapters, usage metering", "Provider, ProviderUsage", "providers/contracts.py, registry.py (existing)"),
    ("analytics", "Events, KPI aggregation", "AnalyticsEvent", "-"),
    ("audit", "Append-only audit events", "AuditEvent", "-"),
]


def build():
    doc(S + "SYSTEM_OVERVIEW.md", "System Overview", CTA, f"""
## Summary
ZOVRENA is a **modular monolith** deployed as a Cloudflare **Python Worker** (`zovrena-api`, existing) exposing versioned JSON APIs for the storefront and the ops console, backed by **D1** (relational), **R2** (media/artifacts), with **LangGraph** running agent workflows inside the same Worker (async only) and checkpointing to D1. Frontends are static assets served from Cloudflare (approach evaluated in 09_FRONTEND_ARCHITECTURE).

## C4 - Context
```mermaid
flowchart TB
  cust([Customer]) -->|HTTPS| zov[ZOVRENA system]
  ops([Owner / Operators]) -->|HTTPS| zov
  zov -->|verify sessions| clerk[Clerk - identity]
  zov -->|optional, disabled by default| prov[Research providers: Tavily, SerpApi, Firecrawl, TinyFish]
  zov -->|optional, disabled| llm[LLM providers: Workers AI / others]
  zov -->|Pilot, approval required| pay[Payment gateway e.g. Midtrans]
  ops -->|manual| sup([Suppliers])
  ops -->|manual| mkt([Marketplaces])
  sup --> courier([Couriers]) --> cust
```

## C4 - Containers
```mermaid
flowchart LR
  subgraph CF[Cloudflare account - owner]
    store[Storefront static assets]
    opsui[Ops console static assets]
    api[zovrena-api Python Worker<br/>modular monolith + LangGraph]
    d1[(D1 zovrena-core)]
    d1c[(D1 zovrena-agent-state<br/>LangGraph checkpoints)]
    r2[(R2 zovrena-media)]
  end
  store -->|fetch /api/v1/storefront| api
  opsui -->|fetch /api/v1 + Bearer| api
  api --> d1
  api --> d1c
  api --> r2
  api --> clerk[Clerk JWKS/public key]
  api -.disabled.-> ext[External providers]
```
Separate D1 database for checkpoints is a proposal (keeps opaque checkpoint blobs out of the transactional DB, isolates growth against the 500 MB Free per-DB limit SRC-005).
""", sources=["SRC-001", "SRC-003", "SRC-005", "SRC-008"], related=["07_SYSTEM_ARCHITECTURE/SYSTEM_COMPONENTS.md", "07_SYSTEM_ARCHITECTURE/TECH_STACK.md", "22_DECISION_RECORDS/ADR-010-modular-monolith.md"])

    doc(S + "SYSTEM_CONTEXT.md", "System Context", CTA, tbl(["External actor/system", "Interaction", "Direction", "Trust level", "Status"], [
        ["Customer browser", "Storefront pages + API", "in", "Untrusted", "Proposed"],
        ["Operator browser", "Ops console + API with Clerk token", "in", "Authenticated, authorized per request", "Proposed"],
        ["Clerk", "Session token verification (JWT public key/JWKS)", "out", "Trusted identity provider", "Selected; verifier not implemented"],
        ["Research providers", "Search/extract/browse", "out", "Untrusted content", "Disabled (registry exists)"],
        ["LLM providers", "Summaries/drafts", "out", "Untrusted output", "Not selected"],
        ["Payment gateway", "Create payment, webhook", "both", "Webhook verified by signature", "Not selected (Pilot)"],
        ["Suppliers", "Order forwarding", "manual", "Business relationship", "Manual in Pilot"],
        ["Marketplaces", "Listing/order ops", "manual", "-", "Manual (no API integration in MVP)"],
        ["Couriers", "Tracking links", "manual/link", "-", "Manual"],
    ]), related=["07_SYSTEM_ARCHITECTURE/SYSTEM_BOUNDARIES.md", "16_SECURITY_GOVERNANCE/THREAT_MODEL.md"])

    doc(S + "SYSTEM_COMPONENTS.md", "System Components", CTA, f"""
## Component diagram (inside zovrena-api)
```mermaid
flowchart TB
  entry[entry.py WorkerEntrypoint / router] --> mw[Middleware: correlation id, auth, authz, idempotency, error mapping]
  mw --> sf[Storefront handlers]
  mw --> opsh[Ops handlers]
  mw --> wh[Webhook handlers]
  sf & opsh & wh --> svc[Application services per module]
  svc --> dom[Domain: state machines, margin, scoring, policies]
  svc --> repo[Repositories - D1 binding]
  svc --> media[Media store - R2 binding]
  svc --> graphs[LangGraph graphs WF-01..WF-05]
  graphs --> nodes[Nodes: deterministic + LLM-assisted]
  nodes --> ports[Provider ports]
  ports --> mock[Mock adapters - default]
  ports -.approved only.-> live[Live adapters]
  graphs --> ckpt[WorkerCloudflareD1Saver]
  svc --> audit[Audit writer]
```

## Components
{tbl(["Component", "Responsibility", "Status"], [
    ["Router (entry.py)", "Route by method+path; existing handles /health and /api/v1/meta", "VERIFIED (minimal)"],
    ["Auth middleware", "Extract token (Bearer/__session), verify via ClerkTokenVerifier, fail closed", "PARTIAL: boundary exists, concrete verifier missing"],
    ["Authorization", "Membership + permission matrix", "NOT IMPLEMENTED"],
    ["Domain modules", "Margin (existing), research mock (existing), state machines", "PARTIAL"],
    ["Repositories", "D1 SQL with prepared statements", "NOT IMPLEMENTED"],
    ["LangGraph graphs", "WF-01..WF-05", "NOT IMPLEMENTED (pending spike)"],
    ["Provider registry", "Default-deny policies", "VERIFIED (code + tests)"],
    ["Audit writer", "Insert audit_events in same batch as change", "Schema exists; writer not implemented"],
])}
""", related=["08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md", "00_FOUNDATION/REPOSITORY_AUDIT.md"])

    doc(S + "SYSTEM_BOUNDARIES.md", "System Boundaries", CTA, tbl(["Boundary", "Inside", "Outside", "Contract"], [
        ["Public vs privileged API", "/api/v1/storefront/* (public read, customer-scoped writes)", "/api/v1/* ops (authenticated)", "Separate route groups, separate rate limits"],
        ["Domain vs providers", "Domain logic", "Provider SDKs", "Ports (ProviderAdapter protocol) - domain never imports SDKs"],
        ["Deterministic vs LLM", "Money, permissions, inventory, transitions, scoring", "Narratives, drafts, summaries", "LLM output is advisory data, validated by schema"],
        ["Transactional vs agent state", "D1 zovrena-core", "D1 zovrena-agent-state (checkpoints)", "Linked by agent_runs.thread_id"],
        ["System vs humans", "Recommendations, drafts", "Approvals, external communication, purchases", "Approval records + interrupts"],
    ]), related=["22_DECISION_RECORDS/ADR-012-provider-abstraction.md"])

    doc(S + "ARCHITECTURE_PRINCIPLES.md", "Architecture Principles", CTA, ol([
        "**Cloudflare-first, Rp0-first:** use Workers Free, D1, R2 free allowances; no VPS; no paid upgrades without approval.",
        "**Python-first:** domain, graphs and API in Python on Python Workers; JS only where the frontend requires it.",
        "**Modular monolith:** one deployable Worker with strict module boundaries; split only with evidence (CPU/startup/size limits).",
        "**Async-only in Workers:** no threads/process pools; LangGraph via ainvoke/astream (SRC-008).",
        "**Ports and adapters** for every external dependency; mock adapters first.",
        "**Fail closed** for auth, authorization, stale data, unknown provider state.",
        "**Idempotent commands** and append-only audit.",
        "**Evidence before adoption:** a package/integration is approved only after the compatibility spike passes (NFR-018).",
        "**Manual, owner-approved deployment;** no CI/CD.",
    ]), related=["02_PRODUCT_STRATEGY/PRODUCT_PRINCIPLES.md", "05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md"])

    doc(S + "TECH_STACK.md", "Technology Stack", CTA, tbl(["Layer", "Choice", "Status", "Evidence / note"], [
        ["Runtime", "Cloudflare Python Workers (Pyodide), Python >= 3.13 per pyproject", "Selected; GA per Cloudflare (Sep 2026)", "SRC-001, SRC-003"],
        ["Tooling", "uv + pywrangler (workers-py) + wrangler", "Selected; pywrangler declared in dev deps", "SRC-002"],
        ["HTTP layer", "Native WorkerEntrypoint router (existing) - optionally FastAPI via workers.asgi later", "Existing minimal router", "SRC-003 ASGI connector exists; FastAPI adds bundle/startup cost - evaluate in spike"],
        ["Database", "Cloudflare D1 (SQLite)", "Selected; migration 0001 authored, not applied", "SRC-005"],
        ["Object storage", "Cloudflare R2", "Proposed", "SRC-006"],
        ["Agent orchestration", "LangGraph (StateGraph, async)", "Selected; pending spike", "SRC-008, SRC-009"],
        ["Checkpointing", "langgraph-checkpoint-cloudflare-d1[worker] WorkerCloudflareD1Saver", "Candidate", "SRC-008 (v0.1.6 adds Worker saver)"],
        ["Model/tool integration", "langchain-core (+ langchain-cloudflare for Workers AI)", "Candidate, only where justified", "SRC-003, SRC-007"],
        ["Identity", "Clerk", "Selected (existing doc)", "SRC-017 (not re-verified)"],
        ["Frontend", "See FRONTEND_STACK.md (recommendation: server-rendered HTML from the Python Worker + small progressive JS for store; static SPA-lite for ops)", "Proposal", "-"],
        ["Tests", "pytest/unittest on CPython + pywrangler dev smoke tests", "Existing: 15 tests pass on CPython 3.12 locally", "Verified in this audit"],
    ]), sources=["SRC-001", "SRC-002", "SRC-003", "SRC-005", "SRC-006", "SRC-007", "SRC-008", "SRC-009", "SRC-017"], related=["07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md", "09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md"])

    doc(S + "ARCHITECTURE_DECISIONS.md", "Architecture Decisions Summary", CTA, tbl(["ADR", "Decision", "Status"], [
        ["ADR-001", "Brand identity and parent relationship", "Accepted (owner-locked)"],
        ["ADR-002", "Commerce-first business direction", "Accepted direction; starting model Proposed"],
        ["ADR-003", "Python-first architecture", "Accepted (owner-locked)"],
        ["ADR-004", "Cloudflare-first infrastructure", "Accepted (owner-locked)"],
        ["ADR-005", "LangGraph as primary orchestration", "Accepted direction; runtime Proposed pending spike"],
        ["ADR-006", "LangChain as supporting layer", "Accepted direction"],
        ["ADR-007", "D1 database direction", "Proposed"],
        ["ADR-008", "Human approval policy", "Accepted (owner-locked)"],
        ["ADR-009", "Rp0-first resource policy", "Accepted (owner-locked)"],
        ["ADR-010", "Modular monolith", "Proposed"],
        ["ADR-011", "Customer/operator experience separation", "Proposed"],
        ["ADR-012", "Provider abstraction and mock-first", "Accepted (existing code)"],
    ]) + "\n\nFull records: 22_DECISION_RECORDS/.", related=["22_DECISION_RECORDS/ADR_TEMPLATE.md"])

    doc(S + "RUNTIME_COMPATIBILITY.md", "Runtime Compatibility (system level)", PY, f"""
This document extends (does not replace) the existing `docs/RUNTIME_COMPATIBILITY.md`.

## Evidence-based findings
{tbl(["Topic", "Finding", "Classification", "Source"], [
    ["Python Workers maturity", "Generally available since Sep 2026; first-class bindings incl. D1, R2, Queues, Workflows, Durable Objects", "VERIFIED (vendor statement)", "SRC-003"],
    ["Package support", "Pure-Python + PyEmscripten wheels (PEP 783) + Pyodide-bundled packages; WebAssembly package support 'still in early stages'", "VERIFIED", "SRC-002"],
    ["HTTP clients / langchain", "Cloudflare states openai, langchain, mcp run natively after upstream fetch-based HTTP client work", "VERIFIED (vendor statement), NOT TESTED by us", "SRC-003"],
    ["LangGraph in Workers", "Only async entry points (ainvoke/astream); sync invoke fails: cannot start threads", "VERIFIED (package README)", "SRC-008"],
    ["D1 checkpointer", "WorkerCloudflareD1Saver uses env.DB; [worker] extra; v0.1.6", "VERIFIED (README), NOT TESTED", "SRC-008"],
    ["CPU limit", "Free: 10 ms CPU/request; network wait not counted; Paid default 30 s", "VERIFIED", "SRC-004"],
    ["Startup", "Global scope must execute within 1 s; large bundles slow startup", "VERIFIED", "SRC-004"],
    ["Worker size", "64 MiB uncompressed (Free and Paid)", "VERIFIED", "SRC-004"],
    ["Subrequests", "Free: 50 per invocation (incl. D1/R2 calls)", "VERIFIED", "SRC-004"],
])}

## Critical unresolved issue: CPU budget on Free plan
LangGraph + langchain-core import and graph compilation in Pyodide may exceed 10 ms CPU per request and/or the 1 s startup limit. This is **NOT VERIFIED either way**. Mitigations to test in the spike:
1. Measure cold/warm CPU per request with `wrangler tail` / dashboard metrics.
2. Keep graph nodes thin; run one graph step per request (resumable via checkpoints) so each invocation stays small.
3. Lazy-import LangGraph only on agent routes.
4. If still over limit: (a) Workflows/Queues to split steps (check Free allowances), (b) keep the LangGraph definition but run agent workflows in a local owner-operated Python process for the pilot (documented fallback, no VPS), or (c) owner approves Workers Paid (USD 5/month - paid, requires approval). Decision recorded in ADR-005.

## Compatibility spike exit criteria
See existing `docs/RUNTIME_COMPATIBILITY.md` steps 1-7 plus: CPU p95 per agent step recorded; startup_time_ms recorded; bundle size recorded; D1 subrequest count per step <= 40.
""", sources=["SRC-002", "SRC-003", "SRC-004", "SRC-008"], related=["12_LANGGRAPH/RUNTIME_COMPATIBILITY.md", "13_LANGCHAIN/COMPATIBILITY_MATRIX.md", "17_INFRASTRUCTURE_DEPLOYMENT/PYTHON_WORKERS_RUNTIME.md"], reqs=["FR-008"],
        questions=["Does a LangGraph step fit in 10 ms CPU on Workers Free? (spike)", "Will the owner approve Workers Paid if not?"])

    doc(S + "ENVIRONMENT_STRATEGY.md", "Environment Strategy", CFA, tbl(["Environment", "Purpose", "Resources", "Data", "Deploy"], [
        ["local", "Development and tests", "pywrangler dev with local D1/R2 (Miniflare state in .wrangler/)", "Fixtures only", "-"],
        ["staging", "Owner acceptance", "Worker zovrena-api-staging, D1 zovrena-core-staging, R2 zovrena-media-staging", "Synthetic", "Manual by owner"],
        ["production", "Live business", "Worker zovrena-api, D1 zovrena-core, D1 zovrena-agent-state, R2 zovrena-media", "Real", "Manual by owner after approval"],
    ]) + "\n\nWrangler environments (`env.staging`) are proposed; current wrangler.jsonc has a single top-level config without bindings (VERIFIED). Free plan allows 10 D1 databases (SRC-005), enough for staging + production.", sources=["SRC-005"], related=["17_INFRASTRUCTURE_DEPLOYMENT/ENVIRONMENT_CONFIGURATION.md"])

    doc(S + "SCALABILITY_STRATEGY.md", "Scalability Strategy", CTA, tbl(["Dimension", "Free-plan ceiling", "Expected pilot load (estimate)", "Strategy when approaching"], [
        ["Requests", "100,000/day (SRC-004)", "< 10,000/day", "Cache storefront GETs at edge (Cache API), static assets don't hit Worker"],
        ["D1 reads", "5M rows/day (SRC-005)", "Low", "Indexes on (workspace_id, status); avoid full scans; cache"],
        ["D1 writes", "100k rows/day", "Low", "Batch audit + change; avoid chatty writes"],
        ["D1 size", "500 MB/DB, 5 GB/account", "< 50 MB", "Separate checkpoint DB; retention policy for checkpoints"],
        ["R2", "10 GB-month, 1M Class A, 10M Class B (SRC-006)", "< 1 GB", "Resize images before upload; cache"],
        ["CPU", "10 ms/request", "Risk for agent routes", "See RUNTIME_COMPATIBILITY"],
    ]), sources=["SRC-004", "SRC-005", "SRC-006"], related=["17_INFRASTRUCTURE_DEPLOYMENT/COST_AND_QUOTA_GOVERNANCE.md"])

    doc(S + "RESILIENCE_STRATEGY.md", "Resilience Strategy", CTA, ul([
        "Idempotency keys on all mutating endpoints (08_BACKEND_ARCHITECTURE/IDEMPOTENCY.md).",
        "Agent runs checkpointed per step; resume after interruption; side effects only after approval nodes and idempotent.",
        "Provider calls: timeout 1-60 s (existing ProviderPolicy), max 3 retries with backoff, circuit breaker per provider (open after 5 consecutive failures for 10 min).",
        "D1 quota exhaustion: storefront serves cached catalog with notice; writes fail closed.",
        "Clerk outage: ops fails closed; storefront browsing unaffected.",
        "Backups: D1 Time Travel (availability on Free to be verified) + periodic `wrangler d1 export` by owner (BACKUP_AND_RECOVERY).",
        "Rollback: Workers versions retained 30 days / 100 versions (SRC-004) -> `wrangler rollback`.",
    ]), sources=["SRC-004"], related=["10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md", "17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md"])

    doc(S + "SYSTEM_DEPENDENCIES.md", "System Dependencies", CTA, tbl(["Dependency", "Type", "Criticality", "Fallback", "Cost class"], [
        ["Cloudflare Workers/D1/R2", "Platform", "Critical", "None (accepted lock-in, mitigated by SQLite portability)", "FREE TIER"],
        ["Clerk", "Identity SaaS", "Critical for ops", "Replace verifier adapter with another OIDC provider", "FREE TIER (not verified)"],
        ["LangGraph / langchain-core", "Library", "High for agents", "Domain mock workflow runs without LangGraph (existing)", "Free (OSS)"],
        ["langgraph-checkpoint-cloudflare-d1", "Library", "High for agents", "Custom D1 saver implementing BaseCheckpointSaver", "Free (MIT)"],
        ["Research providers", "SaaS", "Medium", "Mock / manual evidence entry", "PAID or FREE TIER (unverified)"],
        ["LLM provider", "SaaS / Workers AI", "Medium", "Deterministic templates", "Unverified"],
        ["Payment gateway", "SaaS", "Critical in Pilot", "Marketplace checkout", "Per-transaction fee (SRC-012)"],
    ]), sources=["SRC-012"], related=["14_PROVIDER_INTEGRATION/PROVIDER_REGISTRY.md"])

    doc(S + "TECHNICAL_RISK_REGISTER.md", "Technical Risk Register", CTA, tbl(["ID", "Risk", "L", "I", "Mitigation", "Status"], [
        ["TR-01", "LangGraph step exceeds 10 ms CPU or 1 s startup on Workers Free", "M-H", "H", "Spike; step-per-request; lazy import; fallback options in ADR-005", "Open"],
        ["TR-02", "A transitive dependency lacks a PyEmscripten wheel", "M", "H", "Spike with exact pins; prefer Cloudflare-maintained packages", "Open"],
        ["TR-03", "Clerk Python SDK incompatible with Pyodide", "M", "M", "Implement verifier with Web Crypto (existing doc plan)", "Open"],
        ["TR-04", "D1 Free daily limits hard-fail queries (since 2026-09-01)", "L-M", "H", "Query discipline, caching, monitoring", "Open"],
        ["TR-05", "Checkpoint growth fills D1 500 MB", "M", "M", "Separate DB; retention; delete_thread after completion + 30 days", "Open"],
        ["TR-06", "Interrupt re-execution duplicates side effects", "M", "H", "Side effects after interrupt in separate nodes; idempotency (SRC-009)", "Designed"],
        ["TR-07", "Prompt injection via provider content", "M", "H", "Content as data, schema-validated outputs, no tool execution from content", "Designed"],
        ["TR-08", "Migration 0001 header still says SOVRIVA", "H", "L", "Fix comment in implementation phase (do not edit applied migrations later)", "Open (cosmetic)"],
        ["TR-09", "Single Worker grows beyond size/startup limits", "L", "M", "Split by service binding when measured", "Open"],
        ["TR-10", "Webhook spoofing", "M", "H", "Signature verification + idempotency", "Designed"],
    ]), sources=["SRC-004", "SRC-005", "SRC-009"], related=["01_BRAND_BUSINESS/BUSINESS_RISK_REGISTER.md", "21_ROADMAP/RISKS_AND_BLOCKERS.md"])

    # ---------------- 08 BACKEND ----------------
    doc(BE + "BACKEND_OVERVIEW.md", "Backend Overview", BEA, f"""
Single Python Worker (`src/entry.py`) with modules under `src/zovrena/`. Requests flow: router -> middleware chain -> handler -> application service -> domain + repositories -> response mapper. All handlers async.

```mermaid
sequenceDiagram
  participant C as Client
  participant R as Router
  participant M as Middleware
  participant S as Service
  participant D as Domain
  participant DB as D1
  C->>R: POST /api/v1/products (Bearer, Idempotency-Key)
  R->>M: correlation id, auth, authz(product.write)
  M->>M: idempotency lookup
  M->>S: create_product(cmd, principal)
  S->>D: validate + state machine
  S->>DB: batch([INSERT product, INSERT audit_event, INSERT idempotency])
  S-->>C: 201 {{data}}
```
""", related=["08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md", "08_BACKEND_ARCHITECTURE/APPLICATION_LAYERS.md"])

    doc(BE + "SERVICE_BOUNDARIES.md", "Service (Module) Boundaries", BEA, tbl(["Module", "Responsibility", "Owns entities", "Existing code"], MODULES) + "\n\nRules: modules call each other only through service interfaces; no cross-module SQL joins in writes (reads for dashboards may use read-only queries in analytics). Approvals and audit are cross-cutting services used by all.", related=["10_DATA_ARCHITECTURE/ENTITY_RELATIONSHIP_MODEL.md"])

    doc(BE + "DOMAIN_MODEL.md", "Domain Model", BEA, f"""
```mermaid
classDiagram
  class Workspace
  class Product {{status: ProductStatus; transition(to, actor)}}
  class ProductVariant
  class Supplier {{status}}
  class SupplierOffer {{is_stale(now, window)}}
  class MarginBreakdown {{contribution; margin_percent}}
  class ProductResearch {{score; recommendation}}
  class Evidence {{provider; source_url; retrieved_at}}
  class Approval {{decide(actor, decision, note)}}
  class Order {{status: OrderStatus}}
  class AgentRun {{status; budget; usage}}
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
""", related=["10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md", "08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md"])

    doc(BE + "MODULE_STRUCTURE.md", "Module Structure (proposed)", PY, f"""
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
""", related=["23_IMPLEMENTATION_HANDOFF/BACKEND_IMPLEMENTATION_PLAN.md"])

    doc(BE + "APPLICATION_LAYERS.md", "Application Layers", BEA, tbl(["Layer", "Allowed dependencies", "Forbidden"], [
        ["HTTP (handlers)", "services, schemas", "SQL, provider SDKs"],
        ["Service", "domain, repositories, approvals, audit, graphs", "HTTP objects"],
        ["Domain", "standard library only", "I/O of any kind"],
        ["Repository", "D1 binding", "business decisions"],
        ["Agents/graphs", "services (read), domain, provider ports", "direct SQL writes to transactional tables (must use services)"],
        ["Providers", "fetch / SDKs (if compatible)", "domain imports"],
    ]) + "\n\nEnforced by an import-lint test (NFR-015).", related=["08_BACKEND_ARCHITECTURE/MODULE_STRUCTURE.md"])

    doc(BE + "BUSINESS_LOGIC.md", "Business Logic", BEA, f"""
Implements BUSINESS_RULES BR-R01..BR-R15.

## Margin (existing, VERIFIED by tests)
`calculate_margin()` uses Decimal with ROUND_HALF_UP, rejects negative values and zero price. Proposed changes: accept integer minor units at the boundary; add return_reserve and fee rates in basis points.

## Readiness gate (FR-017)
```python
checks = [
  product.status == "approved",
  supplier.status == "approved",
  not offer.is_stale(now, settings.freshness_hours),
  margin.contribution_margin_bps >= settings.margin_floor_bps,
  media_count >= 1,
  not product.compliance_flags_blocking,
]
```
All checks evaluated (not short-circuited) to return the complete failing list.

## Scoring (FR-010)
Pure function `score(evidence, margin, flags) -> ScoreBreakdown` (03_MARKET_RESEARCH/PRODUCT_OPPORTUNITY_FRAMEWORK.md).
""", related=["05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md"], reqs=["FR-010", "FR-014", "FR-017"])

    doc(BE + "AUTHENTICATION.md", "Authentication", SEC, f"""
Builds on existing `src/zovrena/security/auth.py` (VERIFIED: extracts Bearer or `__session`, requires authorized parties, fails closed, never decodes JWT itself) and `docs/CLERK_INTEGRATION.md`.

## Verifier design (proposed, pending spike)
1. Preferred: networkless verification with Clerk JWT public key (PEM in secret `CLERK_JWT_KEY`) using Web Crypto `crypto.subtle.verify` (RS256) via Pyodide JS interop.
2. Validate: alg == RS256, signature, `iss` == configured issuer, `exp`/`nbf` with 5 s skew, `azp` in `CLERK_AUTHORIZED_PARTIES`, `sid` present.
3. Map `sub` -> `workspace_members.clerk_user_id`.
4. Cache imported key per isolate.

Customers: Clerk customer sign-in is optional (guest checkout); order access by signed order token (HMAC, secret `ORDER_TOKEN_SECRET`) for guests.
""", sources=["SRC-016", "SRC-017"], related=["16_SECURITY_GOVERNANCE/AUTHENTICATION_AND_AUTHORIZATION.md", "15_API_CONTRACTS/API_AUTHENTICATION.md"], reqs=["FR-001"])

    doc(BE + "AUTHORIZATION.md", "Authorization", SEC, f"""
```python
async def authorize(principal, workspace_id, permission):
    m = await members.get(workspace_id, principal.user_id)  # D1
    if m is None or m.status != "active":
        raise NotFound()          # no existence leak across tenants
    if permission not in ROLE_PERMISSIONS[m.role]:
        await audit.denied(...)
        raise Forbidden()
    return m
```
Workspace is resolved from the URL/resource, then verified against membership; never from a client header alone. Permission matrix: 16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md. Resource-level checks (e.g. operator may cancel only own runs) happen in services.
""", related=["16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md"], reqs=["FR-003", "FR-004"])

    doc(BE + "BACKGROUND_PROCESSING.md", "Background Processing", CFA, tbl(["Need", "Option", "Free-plan fit", "Decision"], [
        ["Agent workflow steps", "Step-per-request with checkpoint; client polling triggers next step", "Fits (each request small)", "Proposed default"],
        ["Agent workflow steps (alt)", "Cloudflare Workflows / Queues", "Availability/limits on Free NOT VERIFIED", "Evaluate in spike"],
        ["Offer freshness (WF-06)", "Cron Trigger (Free: 5 per account, SRC-004)", "Fits", "Daily cron (BYOK deploy supports triggers)"],
        ["Post-response work", "ctx.waitUntil (<= 30 s after response)", "Fits for audit/metrics", "Use for non-critical logging only"],
    ]) + "\n\nNote: hosted (platform) deploy does not support cron triggers; this project targets the owner's Cloudflare account (BYOK), where cron triggers are available. If the deployment target changes, WF-06 runs lazily on requests (last_run timestamp in D1).", sources=["SRC-004"], related=["11_AGENTIC_AI/AGENT_LIFECYCLE.md"])

    doc(BE + "EVENT_MODEL.md", "Domain Event Model", BEA, tbl(["Event", "Emitted by", "Consumers", "Payload (key fields)"], [
        ["product.status_changed", "catalog", "audit, analytics, storefront cache purge", "product_id, from, to, actor"],
        ["research.completed", "agents", "approvals", "research_id, score, recommendation"],
        ["approval.decided", "approvals", "agents (resume), catalog/pricing", "approval_id, decision, resource"],
        ["offer.stale", "WF-06", "catalog (pause), ops alerts", "offer_id, checked_at"],
        ["price.changed", "pricing", "storefront cache, audit", "variant_id, old, new"],
        ["order.created / order.paid / order.shipped / order.delivered", "orders/fulfillment", "notifications, analytics", "order_id"],
        ["provider.killed", "providers", "agents (halt)", "provider_id, actor"],
    ]) + "\n\nIn MVP events are in-process (function calls within the same request) plus audit rows; an outbox table is introduced only if Queues are adopted.", related=["19_ANALYTICS_METRICS/EVENT_TAXONOMY.md"])

    doc(BE + "ERROR_HANDLING.md", "Error Handling", BEA, f"""
- Domain raises typed exceptions (ValidationError, NotFound, Forbidden, Conflict, InvalidTransition, BudgetExceeded, ProviderUnavailable, StaleData).
- HTTP layer maps them to the API error model (15_API_CONTRACTS/API_ERROR_MODEL.md).
- Unknown exceptions -> 500 with correlation_id; stack traces only in logs (redacted).
- Never leak existence of other tenants' resources (404 instead of 403 across workspaces).
""", related=["15_API_CONTRACTS/API_ERROR_MODEL.md", "05_PRODUCT_REQUIREMENTS/ERROR_AND_RECOVERY_REQUIREMENTS.md"])

    doc(BE + "LOGGING_AND_OBSERVABILITY.md", "Logging and Observability", BEA, f"""
- Workers observability enabled in wrangler.jsonc (VERIFIED).
- JSON log line per request: ts, level, correlation_id, route, status, duration_ms, workspace_id (hashed), actor (hashed), error_code.
- Never log tokens, secrets, full addresses, phone numbers, provider raw content > 512 chars.
- Log data per request limit 256 KB (SRC-004).
- Agent runs: per node start/end, duration, provider calls, tokens, cost estimate -> agent_runs.usage_json.
""", sources=["SRC-004"], related=["11_AGENTIC_AI/AGENT_OBSERVABILITY.md"])

    doc(BE + "IDEMPOTENCY.md", "Idempotency", BEA, f"""
- Header `Idempotency-Key` (UUID v4, client-generated) required on POST that create resources or trigger side effects (orders, research requests, approvals decisions, price changes, provider activation).
- Table `idempotency_keys(workspace_id, key, route, request_hash, response_status, response_body, created_at)`, PK (workspace_id, key); TTL 24 h (cleanup on access).
- Same key + same request hash -> replay stored response. Same key + different hash -> 422 `idempotency.key_reuse`.
- LangGraph: thread_id = research run id; node side effects keyed by (run_id, node, attempt-independent key).
- Webhooks: dedupe by provider event id.
""", sources=["SRC-009"], related=["05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md"], reqs=["FR-008", "FR-032", "FR-033"])

    doc(BE + "TRANSACTION_STRATEGY.md", "Transaction Strategy", DBA, f"""
- D1 executes `batch()` statements atomically (to be confirmed in spike for Python binding); every state change + its audit event + idempotency record go in one batch.
- Optimistic concurrency: `UPDATE ... SET status=?, updated_at=? WHERE id=? AND status=?`; zero rows changed -> 409.
- No cross-database transactions: checkpoint DB writes and core DB writes are separate; design so the core DB is the source of truth (agent_runs.status) and checkpoints are recoverable.
- Money and stock decisions re-read fresh data inside the command, never trusting values cached in agent state.
""", related=["10_DATA_ARCHITECTURE/D1_ARCHITECTURE.md"], questions=["Confirm D1 batch atomicity semantics in Python Workers binding."])

    doc(BE + "BACKEND_SECURITY.md", "Backend Security", SEC, ul([
        "Parameterized SQL only (prepared statements with bind).",
        "Input validation on every handler (size limits: JSON body <= 256 KB except media).",
        "Output encoding for any server-rendered HTML.",
        "CORS: allow only configured origins for /api/v1 ops; storefront same-origin.",
        "Rate limiting: per IP for storefront writes and auth failures (Cloudflare rate limiting rules on free plan - verify availability) plus application-level counters in D1 for sensitive endpoints.",
        "Security headers: CSP, HSTS, X-Content-Type-Options, Referrer-Policy, frame-ancestors none for ops.",
        "Secrets only via Cloudflare secrets/.dev.vars (gitignored - VERIFIED in .gitignore).",
        "Webhook signature verification with constant-time compare.",
    ]), related=["16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md"])

    # ---------------- 09 FRONTEND ----------------
    doc(FE + "FRONTEND_OVERVIEW.md", "Frontend Overview", FEA, f"""
Current repository has **no frontend** (VERIFIED). Two surfaces are required: Store (public, SEO, mobile-first) and Ops (authenticated, data-dense).

Constraints: Cloudflare hosting, Rp0, Python-first backend, Clerk JS SDK needed for sign-in, accessibility AA, small team.
""", related=["09_FRONTEND_ARCHITECTURE/FRONTEND_STACK.md", "06_UX_UI_DESIGN/UX_STRATEGY.md"])

    doc(FE + "FRONTEND_STACK.md", "Frontend Stack Evaluation", FEA, tbl(["Option", "Compatibility (CF)", "Maintainability", "SEO (store)", "DX", "A11y", "Cost", "Verdict"], [
        ["A. Server-rendered HTML from the Python Worker (Jinja2-like templates) + htmx/Alpine for interactivity", "Good if template lib is pure-Python (Jinja2 is pure Python - verify in spike)", "High (one language)", "Excellent", "Good", "Good (semantic HTML)", "Rp0", "**Recommended for Store**"],
        ["B. Static SPA (Vite + React/Preact) served as Workers static assets, calling the API", "Excellent", "Medium (second language/toolchain)", "Weak without SSR", "Excellent", "Depends", "Rp0", "**Recommended for Ops** (Clerk React SDK, rich tables)"],
        ["C. Full-stack JS framework (Next.js/Nuxt via OpenNext)", "Possible but heavy; build must be Linux", "Low for Python-first team", "Good", "Good", "Good", "Rp0 but complex", "Rejected (conflicts Python-first, deploy complexity)"],
        ["D. Hono (TypeScript) Pages app as BFF + Python Worker API", "Excellent (platform default)", "Medium", "Good (SSR JSX)", "Good", "Good", "Rp0", "Viable alternative for Store if A fails spike"],
    ]) + "\n\nRecommendation (proposal, ADR needed when frontend implementation is authorized): Store = Option A (fallback D); Ops = Option B. Both deployed to the owner's Cloudflare account.", related=["09_FRONTEND_ARCHITECTURE/APPLICATION_STRUCTURE.md", "07_SYSTEM_ARCHITECTURE/TECH_STACK.md"], questions=["Approve split frontend approach (A for Store, B for Ops)?"])

    doc(FE + "APPLICATION_STRUCTURE.md", "Application Structure (proposed)", FEA, f"""
```
web/
  store/                 # Option A: templates rendered by Worker
    templates/ (base.html, home.html, category.html, product.html, cart.html, checkout.html, ...)
    static/ (css tokens, htmx.min.js, store.js)
  ops/                   # Option B: Vite SPA
    src/
      app/ (router, providers: ClerkProvider, QueryClient)
      features/ (catalog, research, suppliers, pricing, approvals, agent-runs, orders, fulfillment, analytics, admin)
      components/ (design-system primitives)
      lib/ (apiClient, idempotency, formatters)
    index.html
```
""", related=["09_FRONTEND_ARCHITECTURE/COMPONENT_ARCHITECTURE.md"])

    doc(FE + "ROUTING_STRATEGY.md", "Routing Strategy", FEA, "Store routes are server routes in the Worker (06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md). Ops is a client-routed SPA under `/ops/*` with history fallback to `/ops/index.html`; API data paths (`/api/v1/*`) are protected server-side regardless of client routing. Deep links preserve filters in query strings.", related=["06_UX_UI_DESIGN/INFORMATION_ARCHITECTURE.md"])

    doc(FE + "STATE_MANAGEMENT.md", "State Management", FEA, ul([
        "Store: server is the source of truth; cart id in an HttpOnly cookie; minimal client state.",
        "Ops: server state via a query cache (e.g. TanStack Query) keyed by URL; no global client store needed initially.",
        "Form state local to forms; drafts autosaved to localStorage (non-sensitive fields only).",
        "Never store tokens in localStorage; Clerk SDK manages session.",
    ]), related=["09_FRONTEND_ARCHITECTURE/API_CLIENT_STRATEGY.md"])

    doc(FE + "API_CLIENT_STRATEGY.md", "API Client Strategy", FEA, ul([
        "Typed client generated from the OpenAPI document (15_API_CONTRACTS/OPENAPI_STRATEGY.md).",
        "Adds `Authorization: Bearer <Clerk token>` (getToken()) and `X-Correlation-Id`; adds `Idempotency-Key` per form instance for mutations.",
        "Maps API error model codes to UI messages (CONTENT_AND_MICROCOPY).",
        "401 -> re-auth flow; 403 -> permission message; 409 -> refresh prompt; 429 -> backoff.",
    ]), related=["15_API_CONTRACTS/API_OVERVIEW.md"])

    doc(FE + "AUTHENTICATION_UI.md", "Authentication UI", FEA, "Ops uses Clerk's hosted/embedded sign-in components (accessibility to be verified). Session token fetched per request. Store: guest by default; optional Clerk sign-in for account pages. Sign-out clears query cache. Environment badge always visible in Ops.", related=["08_BACKEND_ARCHITECTURE/AUTHENTICATION.md"], reqs=["FR-001", "FR-035"])

    doc(FE + "COMPONENT_ARCHITECTURE.md", "Component Architecture", FEA, "Primitives implement 06_UX_UI_DESIGN/COMPONENT_LIBRARY.md with CSS custom-property tokens shared by both surfaces. Feature components compose primitives and own data fetching. Store components render server-side (templates/macros) with progressive enhancement; ops components are client-side.", related=["06_UX_UI_DESIGN/COMPONENT_LIBRARY.md"])

    doc(FE + "FORM_AND_VALIDATION.md", "Form and Validation", FEA, "Client validation mirrors server schemas (generated from OpenAPI where possible) for fast feedback; server validation is authoritative. Errors displayed per FORM_DESIGN. Money parsed to integer minor units before submit.", related=["06_UX_UI_DESIGN/FORM_DESIGN.md"])

    doc(FE + "ERROR_AND_LOADING_HANDLING.md", "Error and Loading Handling", FEA, "Implements 06_UX_UI_DESIGN/EMPTY_LOADING_ERROR_STATES.md. Error boundaries per feature route in Ops; correlation id displayed for 5xx. Polling with exponential backoff for agent runs and payment status.", related=["06_UX_UI_DESIGN/EMPTY_LOADING_ERROR_STATES.md"])

    doc(FE + "FRONTEND_SECURITY.md", "Frontend Security", FEA, ul([
        "Strict CSP (no inline scripts except hashed; allow Clerk domains explicitly).",
        "Escape all user/provider content; never render agent or provider HTML unsanitized.",
        "No secrets in frontend bundles; only Clerk publishable key.",
        "SameSite=Lax cookies; CSRF protection for cookie-authenticated store writes (token or same-origin check).",
        "Subresource integrity for any CDN script.",
    ]), related=["16_SECURITY_GOVERNANCE/SECURITY_ARCHITECTURE.md"])

    doc(FE + "PERFORMANCE_STRATEGY.md", "Performance Strategy", FEA, ul([
        "Store LCP < 2.5 s, CLS < 0.1, INP < 200 ms on mid-range mobile (targets).",
        "Images: responsive sizes, WebP, lazy loading below the fold; R2 + edge cache.",
        "HTML cached at edge for anonymous catalog pages with short TTL and purge on product/price change.",
        "JS budget store < 50 KB gzipped; ops SPA code-split per feature.",
    ]), related=["06_UX_UI_DESIGN/RESPONSIVE_DESIGN.md", "18_TESTING_QUALITY/PERFORMANCE_TESTING.md"])

    # ---------------- 10 DATA ----------------
    doc(DA + "DATA_ARCHITECTURE.md", "Data Architecture", DBA, f"""
## Data classes
{tbl(["Class", "Examples", "Store", "Retention"], [
    ["Transactional", "workspaces, products, suppliers, offers, orders", "D1 zovrena-core", "Business lifetime (orders >= legal minimum, to be confirmed)"],
    ["Personal data", "customers, addresses, tickets", "D1 (encrypted fields)", "Minimal; deletion on request subject to legal retention"],
    ["Research", "product_research, research_evidence", "D1 zovrena-core", "24 months (proposal)"],
    ["Agent execution state", "LangGraph checkpoints", "D1 zovrena-agent-state", "30 days after run completion (proposal)"],
    ["Audit", "audit_events", "D1 zovrena-core", ">= 5 years (proposal; legal review)"],
    ["Objects", "product media, evidence snapshots", "R2", "While referenced + 30 days"],
    ["Analytics", "analytics_events", "D1 (aggregated daily)", "Raw 90 days, aggregates indefinitely"],
])}
""", related=["10_DATA_ARCHITECTURE/DATA_RETENTION.md", "10_DATA_ARCHITECTURE/ENTITY_RELATIONSHIP_MODEL.md"])

    doc(DA + "ENTITY_RELATIONSHIP_MODEL.md", "Entity Relationship Model", DBA, f"""
```mermaid
erDiagram
  WORKSPACES ||--o{{ WORKSPACE_MEMBERS : has
  WORKSPACES ||--o{{ CATEGORIES : has
  CATEGORIES ||--o{{ CATEGORIES : parent
  CATEGORIES ||--o{{ PRODUCTS : classifies
  PRODUCTS ||--o{{ PRODUCT_VARIANTS : has
  PRODUCTS ||--o{{ PRODUCT_MEDIA : has
  PRODUCTS ||--o{{ SUPPLIER_OFFERS : sourced_by
  SUPPLIERS ||--o{{ SUPPLIER_OFFERS : offers
  SUPPLIERS ||--o{{ SUPPLIER_QUALIFICATIONS : assessed_by
  SUPPLIER_OFFERS ||--o{{ COST_COMPONENTS : has
  PRODUCT_VARIANTS ||--o{{ PRICES : priced
  CUSTOMERS ||--o{{ CUSTOMER_ADDRESSES : has
  CUSTOMERS ||--o{{ ORDERS : places
  ORDERS ||--o{{ ORDER_ITEMS : contains
  ORDER_ITEMS }}o--|| PRODUCT_VARIANTS : of
  ORDERS ||--o{{ PAYMENT_REFERENCES : paid_by
  ORDERS ||--o{{ FULFILLMENTS : fulfilled_by
  ORDERS ||--o{{ SUPPORT_TICKETS : about
  ORDERS ||--o{{ RETURN_REQUESTS : returned
  PRODUCT_RESEARCH ||--o{{ RESEARCH_EVIDENCE : supported_by
  AGENT_RUNS ||--o| PRODUCT_RESEARCH : produces
  APPROVAL_REQUESTS }}o--|| WORKSPACES : in
  PROVIDER_POLICIES ||--o{{ PROVIDER_USAGE : meters
  AUDIT_EVENTS }}o--|| WORKSPACES : in
```
All workspace-scoped tables carry `workspace_id` and use composite foreign keys `(workspace_id, id)` as the existing migration does (VERIFIED in 0001 for products/offers/categories/suppliers).

## Entity catalogue
{tbl(["Entity", "Table", "Module (owner)", "Data class", "Key fields", "Relationships", "In migration 0001?"], ENTITIES)}
""", related=["10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md", "10_DATA_ARCHITECTURE/DATA_DICTIONARY.md"])

    doc(DA + "DATABASE_SCHEMA.md", "Database Schema", DBA, f"""
## Existing (VERIFIED - `migrations/0001_commerce_core.sql`, not applied to any D1)
Tables: workspaces, workspace_members, categories, suppliers, products, supplier_offers, approval_requests, audit_events + 10 indexes. Tests in `tests/test_schema.py` pass on SQLite (verified in this audit).

## Proposed migration 0002 (documentation only - NOT to be applied in this phase)
```sql
-- 0002_commerce_extended.sql (PROPOSED)
CREATE TABLE product_variants (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  product_id TEXT NOT NULL, sku TEXT NOT NULL, option_values_json TEXT NOT NULL DEFAULT '{{}}' CHECK (json_valid(option_values_json)),
  weight_grams INTEGER CHECK (weight_grams IS NULL OR weight_grams > 0),
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','inactive')),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  UNIQUE (workspace_id, id), UNIQUE (workspace_id, sku),
  FOREIGN KEY (workspace_id, product_id) REFERENCES products(workspace_id, id) ON DELETE CASCADE
);
CREATE TABLE prices (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL, variant_id TEXT NOT NULL,
  amount_minor INTEGER NOT NULL CHECK (amount_minor > 0), currency TEXT NOT NULL DEFAULT 'IDR',
  valid_from TEXT NOT NULL, valid_to TEXT, approval_id TEXT,
  FOREIGN KEY (workspace_id, variant_id) REFERENCES product_variants(workspace_id, id) ON DELETE CASCADE
);
CREATE TABLE product_research (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  run_id TEXT NOT NULL, product_id TEXT, query_json TEXT NOT NULL CHECK (json_valid(query_json)),
  score INTEGER CHECK (score BETWEEN 0 AND 100), score_breakdown_json TEXT CHECK (score_breakdown_json IS NULL OR json_valid(score_breakdown_json)),
  recommendation TEXT CHECK (recommendation IN ('approve','more_evidence','reject')),
  status TEXT NOT NULL DEFAULT 'running', created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE research_evidence (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL, research_id TEXT NOT NULL REFERENCES product_research(id) ON DELETE CASCADE,
  provider_id TEXT NOT NULL, source_url TEXT NOT NULL, retrieved_at TEXT NOT NULL,
  evidence_type TEXT NOT NULL CHECK (evidence_type IN ('demand_signal','price_point','competitor','supplier_fact','compliance','review_theme')),
  excerpt TEXT NOT NULL DEFAULT '', excerpt_sha256 TEXT NOT NULL, confidence TEXT NOT NULL CHECK (confidence IN ('low','medium','high')),
  accepted INTEGER NOT NULL DEFAULT 0 CHECK (accepted IN (0,1))
);
CREATE TABLE agent_runs (
  id TEXT PRIMARY KEY, workspace_id TEXT NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
  workflow_id TEXT NOT NULL, thread_id TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL CHECK (status IN ('queued','running','waiting_approval','completed','failed','cancelled','halted_budget')),
  started_by TEXT NOT NULL, budget_json TEXT NOT NULL CHECK (json_valid(budget_json)),
  usage_json TEXT NOT NULL DEFAULT '{{}}' CHECK (json_valid(usage_json)), error_code TEXT,
  correlation_id TEXT NOT NULL, started_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), ended_at TEXT
);
CREATE TABLE idempotency_keys (
  workspace_id TEXT NOT NULL, key TEXT NOT NULL, route TEXT NOT NULL, request_hash TEXT NOT NULL,
  response_status INTEGER, response_body TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  PRIMARY KEY (workspace_id, key)
);
-- Further tables (customers, customer_addresses, carts, orders, order_items, payment_references,
-- fulfillments, support_tickets, return_requests, product_media, supplier_qualifications,
-- cost_components, provider_policies, provider_usage, analytics_events) follow the same
-- conventions; columns listed in DATA_DICTIONARY.md.
```

## Required change to existing schema (proposal)
`approval_requests.resource_type` CHECK must be extended with: price_change, publication, refund, order_cancellation, research_recommendation. SQLite cannot alter CHECK constraints in place -> table rebuild migration (copy, drop, rename) executed only with owner approval.

## Known issue
Migration 0001 header comment still reads 'SOVRIVA commerce core' (VERIFIED). Cosmetic; fix before first application to any D1 database.
""", related=["10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md", "10_DATA_ARCHITECTURE/DATA_DICTIONARY.md", "00_FOUNDATION/REPOSITORY_AUDIT.md"])

    dd = []
    for e in ENTITIES:
        for fld in e[4].split(", "):
            dd.append((e[0], e[1].split(" ")[0], fld.split(" ")[0], fld, e[3]))
    doc(DA + "DATA_DICTIONARY.md", "Data Dictionary", DBA, "Conventions: ids are TEXT (ULID proposed for sortable ids), timestamps ISO-8601 UTC text (as in 0001), money `*_minor` INTEGER, JSON columns validated with json_valid, `_enc` suffix = application-level encrypted.\n\n" + tbl(["Entity", "Table", "Field", "Definition / notes", "Data class"], dd), related=["10_DATA_ARCHITECTURE/DATABASE_SCHEMA.md"])

    doc(DA + "D1_ARCHITECTURE.md", "D1 Architecture", DBA, f"""
{tbl(["Database", "Binding", "Content", "Free-plan budget"], [
    ["zovrena-core", "DB", "Transactional, research, audit, idempotency", "500 MB max/DB (SRC-005)"],
    ["zovrena-agent-state", "AGENT_DB", "LangGraph checkpoints (WorkerCloudflareD1Saver tables)", "500 MB max/DB"],
    ["*-staging variants", "same bindings in env.staging", "Synthetic data", "Counts toward 10 DBs/account"],
])}

Query rules: always filter by workspace_id first; index (workspace_id, status[, created_at]); cursor pagination by (created_at, id); avoid SELECT *; LIMIT always set. Daily limits enforced since 2026-09-01: queries fail after 5M rows read / 100k rows written per day on Free (SRC-005, partially verified).
""", sources=["SRC-005", "SRC-008"], related=["17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md"])

    doc(DA + "R2_STORAGE_STRATEGY.md", "R2 Storage Strategy", DBA, f"""
- Bucket `zovrena-media` (private). Keys: `ws/{{workspace_id}}/products/{{product_id}}/{{media_id}}.{{ext}}`; evidence snapshots `ws/{{workspace_id}}/evidence/{{research_id}}/{{evidence_id}}.txt` (optional, text only).
- Served through the Worker (authorization for private objects; public product images with long cache headers) - no public bucket in MVP.
- Free allowance: 10 GB-month, 1M Class A, 10M Class B per month; egress free (SRC-006).
- Uploads validated (mime sniffing, size <= 5 MB); EXIF stripped client-side before upload where possible.
""", sources=["SRC-006"], related=["17_INFRASTRUCTURE_DEPLOYMENT/R2_DEPLOYMENT.md"], reqs=["FR-007"])

    doc(DA + "MIGRATION_STRATEGY.md", "Migration Strategy", DBA, ol([
        "Numbered SQL files in `migrations/` (existing convention 0001).",
        "Never edit a migration after it is applied to any shared database; add a new one.",
        "Apply locally: `npx wrangler d1 migrations apply zovrena-core --local`.",
        "Staging then production only with explicit owner approval each time (PRODUCTION_CHANGE_POLICY); take an export backup first.",
        "Destructive changes (table rebuilds) use copy-then-swap and are reviewed line by line.",
        "Schema tests run against every migration in CPython sqlite3 (existing pattern in tests/test_schema.py).",
    ]), related=["17_INFRASTRUCTURE_DEPLOYMENT/D1_DEPLOYMENT.md", "16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md"])

    doc(DA + "SEED_AND_FIXTURE_POLICY.md", "Seed and Fixture Policy", DBA, ul([
        "Fixtures are synthetic and clearly fake (e.g. 'Supplier Contoh A', example.com URLs).",
        "No real customer data in fixtures, staging or tests.",
        "Provider mock fixtures are deterministic JSON files under tests/fixtures/providers/.",
        "Seeds never run against production.",
    ]), related=["18_TESTING_QUALITY/INTEGRATION_TESTING.md"])

    doc(DA + "DATA_VALIDATION.md", "Data Validation", DBA, tbl(["Layer", "Validation"], [
        ["Database", "CHECK constraints (length, enums, non-negative money, json_valid), FKs, UNIQUE (existing pattern)"],
        ["Domain", "State transitions, business rules BR-R*"],
        ["API", "Schema validation (types, lengths, formats), size limits"],
        ["Agent", "Structured output schemas for LLM results; evidence provenance validation"],
    ]), related=["05_PRODUCT_REQUIREMENTS/BUSINESS_RULES.md"])

    doc(DA + "DATA_RETENTION.md", "Data Retention", DBA, tbl(["Data", "Retention (proposal)", "Deletion method", "Legal check needed"], [
        ["Orders & payment references", "10 years (accounting assumption)", "Archive export", "Yes"],
        ["Customer profile", "Until deletion request or 3 years inactivity", "Anonymize (keep order financials)", "Yes (UU PDP)"],
        ["Support tickets", "3 years", "Delete/anonymize", "Yes"],
        ["Audit events", "5 years", "Archive export", "Yes"],
        ["Agent checkpoints", "30 days after run end", "delete_thread", "No"],
        ["Research evidence", "24 months", "Delete", "No"],
        ["Raw analytics events", "90 days", "Delete after aggregation", "No"],
    ]), sources=["SRC-015"], related=["16_SECURITY_GOVERNANCE/DATA_PRIVACY.md"])

    doc(DA + "BACKUP_AND_RECOVERY.md", "Backup and Recovery", DBA, ul([
        "Before any production migration: `wrangler d1 export zovrena-core --output=backup-YYYY-MM-DD.sql` by owner; store encrypted off-repo (never commit).",
        "Weekly export by owner during pilot (manual; no CI).",
        "D1 Time Travel point-in-time restore: duration on Free plan to be verified (SRC-005 lists it in limits; value not captured).",
        "R2: object versioning not assumed; media re-uploadable from source.",
        "Recovery objectives (proposal): RPO 24 h, RTO 4 h for pilot.",
        "Restore drill once before Pilot launch.",
    ]), sources=["SRC-005"], related=["17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md"], questions=["Confirm D1 Time Travel retention on Free plan."])

    doc(DA + "DATA_ACCESS_CONTROL.md", "Data Access Control", SEC, tbl(["Data", "owner", "admin", "operator", "analyst", "customer"], [
        ["Catalog/suppliers", "RW", "RW", "RW", "R", "published only"],
        ["Costs & margins", "RW", "R", "R", "R", "-"],
        ["Customer PII", "R (audited reveal)", "R (audited reveal)", "masked", "-", "own"],
        ["Orders", "RW", "RW", "RW", "aggregates", "own"],
        ["Audit", "R", "R", "-", "-", "-"],
        ["Agent state", "R", "R", "R (redacted)", "R (redacted)", "-"],
        ["Provider secrets", "set via wrangler only, never readable via API", "-", "-", "-", "-"],
    ]), related=["16_SECURITY_GOVERNANCE/ROLE_PERMISSION_MATRIX.md"])
