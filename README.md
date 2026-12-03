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

This repository is being initialized. The first milestone is an auditable architecture and a mock-only vertical slice, not a production commerce launch. See the roadmap for acceptance criteria.
