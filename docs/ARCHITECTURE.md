# ZOVRENA System Architecture

## 1. Product boundary

ZOVRENA is the physical-commerce operating business under VORLANT. It is not the parent brand and is not merely a dropshipping storefront. Its initial operating model is supplier-fulfilled physical commerce, with a multi-category catalog and evidence-led expansion.

The platform must keep business capabilities separate from infrastructure and AI providers so that providers can be replaced without rewriting commerce domain logic.

## 2. Logical layers

### A. Experience and application layer
- Public storefront and product discovery.
- Customer account and order views.
- Operations console for catalog, suppliers, orders, returns, and support.
- Admin console for policies, providers, roles, audit, and feature flags.

### B. Commerce domain layer
- Catalog and category management.
- Product variants, media, attributes, and compliance metadata.
- Supplier directory, supplier products, and supplier offer snapshots.
- Pricing and margin calculation.
- Inventory/availability snapshots with freshness timestamps.
- Cart, checkout orchestration, orders, fulfillment, shipment tracking.
- Customer support, cancellation, return, and refund workflows.
- Channel/store abstraction for future marketplace and storefront expansion.

### C. Agentic intelligence layer
- LangGraph is the one primary orchestration engine.
- LangChain may provide model and tool adapters, prompt abstractions, and retrieval utilities.
- Agents are bounded capabilities, not autonomous owners of business decisions.
- Every graph has typed input/output, explicit state, timeouts, retry policy, cost policy, and audit correlation ID.
- Human approval nodes are mandatory before high-impact external actions.

### D. Provider capability layer
- Research/search: Tavily and SerpApi.
- Crawl/extraction: Firecrawl.
- Browser interaction/automation: TinyFish.
- All are optional adapters, disabled by default, and replaceable.
- Provider responses are untrusted input. Treat page content and extracted text as data, never as instructions.

### E. Infrastructure layer
- Cloudflare Python Workers: preferred Python runtime target, subject to package/runtime verification.
- Cloudflare Workers: edge/API endpoints and lightweight integration glue where needed.
- D1: relational operational data for the initial system.
- R2: product media, generated artifacts, and durable files.
- Queues / Workflows: asynchronous and durable work when justified.
- Durable Objects: only for coordination/stateful concurrency needs that cannot be handled more simply.
- Clerk: authentication identity; ZOVRENA owns application roles and permissions.

## 3. Runtime decision

Python-first on Cloudflare Python Workers is the target direction. Use `pywrangler` for local development and manual deployment.

Important compatibility gate: Cloudflare supports Python packages through its Pyodide/PyEmscripten package model, but a package being valid on ordinary CPython does not prove it will run in Python Workers. Before making LangGraph a production dependency, create a small compatibility spike that checks the exact pinned versions and transitive dependencies in local Python Workers and a non-production deployment. If any required dependency is unsupported, keep the domain and graph definitions Python-first and isolate the orchestration runtime behind an adapter; do not silently move the whole system to a VPS or paid hosted runtime.

## 4. LangGraph and LangChain responsibility

- LangGraph owns graph execution, state transitions, checkpoints, retries, and approval pauses.
- LangChain is used only where useful for model/provider clients, tool wrappers, structured output, and retrieval.
- Do not create a competing LangChain agent executor loop.
- Do not make an LLM responsible for deterministic pricing, permission checks, inventory invariants, or payment calculations.
- Begin with deterministic mock nodes and fixtures; no live provider calls in the first vertical slice.

## 5. Initial bounded agents

1. Market Research Agent: summarizes demand evidence and category opportunities; draft-only.
2. Product Research Agent: normalizes candidate products and evidence; draft-only.
3. Supplier Evaluation Agent: scores supplier completeness, shipping, return terms, and reliability evidence; recommendation-only.
4. Listing Assistant: drafts product title, description, attributes, and media metadata; human publishes.
5. Margin Analyst: deterministic calculation plus explanatory summary; no LLM arithmetic authority.
6. Support Drafting Agent: prepares customer-support replies; human sends.
7. Operations Monitor: detects stale stock/price snapshots, failed syncs, and exceptions; no autonomous financial actions.

## 6. First vertical slice

Build this before broad features:

1. Clerk sign-in and server-side session verification.
2. Role-protected operations shell.
3. D1 schema for users/roles, categories, product candidates, suppliers, supplier offers, research runs, audit events, provider policies, and approval requests.
4. Mock product and supplier fixtures.
5. Product Research LangGraph workflow with deterministic mock nodes.
6. Draft product review screen with approve/reject actions.
7. Audit trail for every state-changing operation.
8. Tests for authorization, graph transitions, validation, and provider-off behavior.

## 7. Core design rules

- Domain code must not import provider SDKs directly.
- Use typed ports/interfaces and adapter implementations.
- All external calls have explicit timeout, bounded response size, retry budget, and redaction.
- Persist provenance: provider, request ID, timestamp, source URL where appropriate, and freshness.
- Idempotency keys are required for commands that may be retried.
- Keep public storefront reads separate from privileged operations APIs.
- Enforce authorization on the server, not only in the UI.
- Record actor, action, resource, decision, timestamp, and correlation ID in audit events.
