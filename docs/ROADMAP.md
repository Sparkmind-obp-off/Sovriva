# ZOVRENA Delivery Roadmap

## Phase 0 — Repository and architecture foundation
- [x] Initialize project direction and architecture documentation.
- [x] Define provider-off/mock-first policy.
- [x] Define authentication, authorization, and approval boundaries.
- [x] Add minimal project scaffold and Cloudflare Python Worker health endpoint.
- [ ] Add threat model and data classification.

Acceptance: architecture is reviewable; repository has a minimal Worker entry point; no secrets or paid resources are required.

## Phase 1 — Runtime and identity spike
- [x] Create minimal Cloudflare Python Worker with health endpoint.
- [ ] Verify local Python Worker execution and non-production deployment.
- [ ] Verify D1 and R2 bindings.
- [ ] Verify Clerk session verification server-side.
- [ ] Test exact pinned LangGraph dependencies under Python Workers.
- [ ] Record supported/unsupported packages and deployment constraints.
- [ ] Add a manual deployment runbook; no GitHub Actions.

Acceptance: local test and non-production deployment work without paid infrastructure or live provider keys.

## Phase 2 — Commerce foundation
- [x] Add initial D1-compatible commerce schema for workspaces, membership, categories, suppliers, products, supplier offers, approvals, and audit events.
- [x] Add schema tests for core tables, required fields, non-negative costs, supplier reference protection, and workspace isolation.
- [ ] Execute schema tests and validate migration on a disposable local D1/SQLite database.
- [ ] Add mock catalog and supplier fixtures.
- [ ] Add repository/service layer and product/supplier operations APIs.
- [ ] Add role-protected operations interface.
- [x] Keep deterministic pricing and margin calculator in the domain layer.

Acceptance: operators can manage mock products and suppliers with authorization and audit coverage.

## Phase 3 — First agentic vertical slice
- [ ] LangGraph product research workflow using mock nodes.
- [ ] Typed graph state and deterministic validation.
- [ ] Draft-only recommendations.
- [ ] Human review and approval.
- [ ] Graph run history and audit correlation.
- [ ] Tests for success, failure, retries, and approval pause/resume.

Acceptance: one complete research-to-review workflow works without live providers or autonomous external actions.

## Phase 4 — Provider adapters
- [ ] Common adapter interfaces.
- [ ] Tavily read-only search adapter.
- [ ] Firecrawl public-page extraction adapter.
- [ ] SerpApi search adapter if justified.
- [ ] TinyFish browser capability only for explicitly authorized tasks.
- [ ] Per-provider kill switch, quotas, timeouts, and cost visibility.

Acceptance: each provider can be independently disabled and replaced; mock mode remains fully tested.

## Phase 5 — Commerce launch readiness
- [ ] Select initial categories from evidence.
- [ ] Validate supplier terms, shipping, return handling, and product quality.
- [ ] Customer storefront and checkout design.
- [ ] Payment and order lifecycle integration only after provider and legal review.
- [ ] Fulfillment and customer support procedures.
- [ ] Operational dashboards and incident runbooks.

Acceptance: no product goes live until supplier, margin, shipping, returns, customer support, and payment flows are validated.

## Phase 6 — Expansion
- [ ] Additional categories and suppliers.
- [ ] Multiple storefronts/channels.
- [ ] Affiliate/reseller and other commerce models where justified.
- [ ] More bounded agents with measurable operational benefit.
- [ ] Localization and international market support.

## Delivery rules

- Work in small, reviewable commits.
- Preserve existing user data and repository history.
- Do not overwrite existing files without fetching and checking their current content.
- Do not add paid services or paid plans without explicit owner approval.
- Do not add GitHub Actions or mandatory CI/CD.
- Keep production actions owner-approved and manually deployable.
- Never apply a migration to production without explicit owner approval.

## Current implementation snapshot (2026-12-02)

- Repository contains the Cloudflare Python Worker health/meta entrypoint and Wrangler configuration.
- Provider contracts and default-off registry exist for Tavily, SerpApi, Firecrawl, and TinyFish.
- Deterministic margin calculation and a mock-only product research workflow exist.
- Cloudflare/LangGraph runtime compatibility and Clerk integration records exist.
- A fail-closed authentication boundary and Clerk environment placeholders exist; concrete cryptographic Clerk verification and frontend sign-in UI remain pending.
- Added `migrations/0001_commerce_core.sql` for workspace-scoped commerce records. Composite foreign keys prevent products/offers from crossing workspace boundaries.
- Added `tests/test_schema.py` for schema and tenant-isolation constraints. Tests are authored but have not yet been executed in a local checkout.
- The migration has not been applied to any D1 database.
- LangGraph graph execution/checkpointing, D1 repository APIs, UI, and live provider adapters remain pending.
