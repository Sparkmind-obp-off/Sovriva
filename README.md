# ZOVRENA

> **Brand decision (2026-12-02):** ZOVRENA is the locked physical-commerce child brand under VORLANT. The prior SOVRIVA working name is retired for this project. Domain and trademark checks were reported by the owner; this repository does not constitute legal clearance or guarantee registration.

**ZOVRENA is a multi-category physical-commerce business built to operate through an agentic commerce system.** It is a child business brand under VORLANT.

This repository is the implementation home for the ZOVRENA commerce platform and its agentic operating capabilities.

## Business direction

- Physical products across multiple categories; initial category selection is evidence-led, not assumed.
- Dropshipping and supplier-fulfilled commerce as initial low-capital fulfillment models.
- Multi-supplier and, when justified, multi-store capabilities.
- Indonesia-first market validation, with architecture that does not hard-code one geography.
- Human accountability for supplier approval, pricing, customer-impacting actions, payments, refunds, and production changes.

## Architecture baseline

- **Cloudflare-first infrastructure:** Workers / Python Workers, D1, R2, Queues, and Workflows where appropriate.
- **Python-first agent runtime:** Python Workers are the preferred execution target.
- **LangGraph:** the single primary agent orchestration and state-graph layer.
- **LangChain:** supporting model, tool, and integration abstractions where they add value; it is not a second orchestration loop.
- **Provider adapters:** TinyFish, Firecrawl, Tavily, and SerpApi are optional capabilities behind a common interface.
- **Mock-first development:** provider calls are disabled by default; tests and demos use deterministic fixtures.
- **Clerk:** authentication and identity; authorization is enforced server-side with ZOVRENA roles and permissions.

## Non-negotiable operating constraints

1. Rp0-first. Do not introduce paid services, paid plans, paid actors, prepaid credits, or paid infrastructure without explicit owner approval.
2. No VPS requirement.
3. No GitHub Actions or CI/CD workflow requirement. Deployment is manual and owner-controlled.
4. Never commit API keys, tokens, secrets, or production credentials.
5. Provider integrations are off by default and must have timeouts, quotas, audit events, and kill switches.
6. No autonomous live purchasing, supplier commitments, order placement, refunds, or other irreversible financial actions without an explicit human approval gate.
7. Do not claim a provider, model, package, or Cloudflare binding is available until verified in the target runtime/account.

## Current implementation (deployed 2026-12-03)

Live: https://app.zovrena.biz.id. This is a single Python Worker (`zovrena-api`) with D1 `zovrena-production`, schema `0002_commerce_os`.

| Area | Routes |
|---|---|
| Storefront (public) | `/`, `/produk`, `/produk/{slug}`, `/keranjang`, `/checkout`, `/akun`, `/akun/pesanan/{id}` |
| Ops console (members only) | `/app` with 13 menus: dashboard, products, categories, suppliers, margin calculator, research, AI agents, approvals, orders, providers, settings, members, audit |
| Store API | `GET /api/v1/store/{info,categories,products,products/{slug}}`, `POST /api/v1/store/cart/quote`, `POST /api/v1/store/checkout` (Idempotency-Key), `GET/PUT /api/v1/store/me`, `GET /api/v1/store/me/orders[/{id}]`, `POST …/cancel` |
| Ops API | `/api/v1/workspaces/{ws}/…` covering dashboard, settings, categories, products (+variants, readiness, publication/price-change requests), suppliers (+offers), pricing/calculate, agents, agent-runs, research, providers, approvals (+decision), orders (+transitions, payments, fulfillment, fulfillment/refund requests), members, audit-events |
| System | `/health`, `/api/v1/meta`, `/api/v1/auth/config`, `/api/v1/me`, `POST /api/v1/workspaces` |

- **Agents:** 6 LangGraph `StateGraph` workflows (`product_research`, `listing_preparation`, `supplier_evaluation`, `order_exception_analysis`, `support_reply_draft`, `performance_analysis`) with per-node snapshot history in D1 (native resumable checkpoints are on the hardening branch). Text comes from a deterministic renderer (`zovrena.agents.text`, Rp0); no real LLM is called. Consequential outcomes create `action_approvals`.
- **Money and commerce:** payment mode is `manual` (no gateway). Fulfillment and refunds are approved in the app and then executed manually. Publication, price changes on published products and refunds are owner-only decisions.
- **Environment variables:** `APP_ENV`, `CLERK_PUBLISHABLE_KEY`, `CLERK_AUTHORIZED_PARTIES`, `OWNER_CLERK_USER_IDS` (empty means workspace creation is disabled), `STOREFRONT_WORKSPACE_ID` (unset means the store shows a "not opened yet" state). No secrets are required.
- **Tests:** `python3 -m pytest -q`. Real-runtime E2E scripts are in `tools/e2e/` (run them against `uv run pywrangler dev`).
- **Deploy:** `uv sync --python 3.13 && uv run pywrangler deploy`. Back up D1 with `wrangler d1 export --remote` before any migration.
- **Store activation (owner):** (1) sign in with Google; (2) approve adding your Clerk user ID to `OWNER_CLERK_USER_IDS`; (3) create the workspace; (4) set `STOREFRONT_WORKSPACE_ID` to that workspace ID; (5) enable the store in Settings and publish real products through the approval flow.
- Deployment history: `docs/23_IMPLEMENTATION_HANDOFF/PRODUCTION_DEPLOYMENT_LOG.md`.

## Start here

- **[ZOVRENA Master Blueprint](docs/ZOVRENA_MASTER_BLUEPRINT.md)** - single source of truth (documentation system v1.0, `docs/00_FOUNDATION` .. `docs/23_IMPLEMENTATION_HANDOFF`; proposals await owner approval)
- [Brand decision and naming record](docs/BRAND_IDENTITY.md)

- [Architecture](docs/ARCHITECTURE.md)
- [Cloudflare/LangGraph runtime compatibility](docs/RUNTIME_COMPATIBILITY.md)
- [Clerk authentication integration](docs/CLERK_INTEGRATION.md)
- [Provider policy](docs/PROVIDER_POLICY.md)
- [Delivery roadmap](docs/ROADMAP.md)
- [Security and approvals](docs/SECURITY_AND_APPROVALS.md)

## Phase 1 (Clerk authentication)

See [docs/23_IMPLEMENTATION_HANDOFF/PHASE1_CLERK_AUTH.md](docs/23_IMPLEMENTATION_HANDOFF/PHASE1_CLERK_AUTH.md): RS256 Clerk session verification in the Python Worker, workspace RBAC, audit, Ops console (`/sign-in`, `/app`). Run tests with `python3 -m pytest -q`.

## Current implementation status

The Commerce OS is implemented and deployed (see above). Release 2 (agent hardening + real providers) adds the following (migrations 0003 and 0004):
- native LangGraph checkpoints in D1, with resume (`POST /api/v1/workspaces/{ws}/agent-runs/{id}/resume`);
- idempotent agent runs (`Idempotency-Key`);
- a default-deny provider gateway with real adapters (TinyFish Search/Fetch, Tavily, Firecrawl; SerpApi pending key), D1 quotas, persistent provider audit and owner kill switches;
- research search/extract in the console and manual payment instructions for customers;
- removal of direct LangChain usage.

See [docs/23_IMPLEMENTATION_HANDOFF/AGENT_HARDENING_HANDOFF.md](docs/23_IMPLEMENTATION_HANDOFF/AGENT_HARDENING_HANDOFF.md).
