from lib import doc, tbl, ul, ol
from data import FRS, tc_for, ac_index

IN = "17_INFRASTRUCTURE_DEPLOYMENT/"
TQ = "18_TESTING_QUALITY/"
AN = "19_ANALYTICS_METRICS/"
OP = "20_OPERATIONS/"
CFA, QA, POS, PM, SEC = "Cloudflare Solutions Architect", "QA and Test Architect", "Product Operations Strategist", "Product Manager", "Security Architect"

WRANGLER = '''{
  "$schema": "node_modules/wrangler/config-schema.json",
  "name": "zovrena-api",
  "main": "src/entry.py",
  "compatibility_date": "2026-12-02",
  "compatibility_flags": ["python_workers"],
  "observability": { "enabled": true },
  // PROPOSED additions - not applied in this phase:
  "d1_databases": [
    { "binding": "DB", "database_name": "zovrena-core", "database_id": "<from wrangler d1 create>" },
    { "binding": "AGENT_DB", "database_name": "zovrena-agent-state", "database_id": "<...>" }
  ],
  "r2_buckets": [ { "binding": "MEDIA", "bucket_name": "zovrena-media" } ],
  "vars": { "APP_ENV": "production", "PROVIDER_MODE": "mock", "CLERK_AUTHORIZED_PARTIES": "https://zovrena.biz.id" },
  "triggers": { "crons": ["0 1 * * *"] },   // WF-06 daily (BYOK only)
  "env": {
    "staging": {
      "name": "zovrena-api-staging",
      "d1_databases": [
        { "binding": "DB", "database_name": "zovrena-core-staging", "database_id": "<...>" },
        { "binding": "AGENT_DB", "database_name": "zovrena-agent-state-staging", "database_id": "<...>" }
      ],
      "r2_buckets": [ { "binding": "MEDIA", "bucket_name": "zovrena-media-staging" } ],
      "vars": { "APP_ENV": "staging", "PROVIDER_MODE": "mock" }
    }
  }
}'''


def build():
    doc(IN + "CLOUDFLARE_ARCHITECTURE.md", "Cloudflare Architecture", CFA, f"""
## Deployment target
**Owner's own Cloudflare account (BYOK)** - owner stated deployment will later use the BYOK path (conversation 2026-12-02). Not executed in this phase.

```mermaid
flowchart TB
  subgraph Zone[zovrena.biz.id zone - owner account]
    DNS[DNS records - unchanged in this phase]
  end
  subgraph Workers
    API[zovrena-api Python Worker]
    APIS[zovrena-api-staging]
  end
  subgraph Data
    D1C[(D1 zovrena-core)]
    D1A[(D1 zovrena-agent-state)]
    R2M[(R2 zovrena-media)]
  end
  subgraph Static
    ST[Store + Ops static assets - Workers static assets or Pages]
  end
  DNS --> API
  DNS --> ST
  API --> D1C & D1A & R2M
```

## Important deployment-tooling note
The existing project is a **Python Worker** deployed with `pywrangler deploy` / `wrangler deploy`, not a Cloudflare Pages project. The generic BYOK Pages workflow (`wrangler pages deploy dist`) does not deploy Python Workers; static frontends may use Pages or Workers static assets. The BYOK deployment runbook must therefore cover `wrangler deploy` for the API Worker plus (optionally) `wrangler pages deploy` for static assets - to be finalised when deployment is authorized.
""", sources=["SRC-001", "SRC-002"], related=["17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md", "22_DECISION_RECORDS/ADR-004-cloudflare-first.md"], questions=["Static frontends on Workers static assets (single deployable) or Pages (separate project)?"])

    doc(IN + "PYTHON_WORKERS_RUNTIME.md", "Python Workers Runtime", CFA, tbl(["Aspect", "Fact", "Source"], [
        ["Status", "Generally available (Sep 2026)", "SRC-003"],
        ["Tooling", "`uv run pywrangler dev` / `uv run pywrangler deploy`; dependencies bundled on deploy", "SRC-002"],
        ["Packages", "Pure-Python, PyEmscripten wheels, Pyodide-bundled", "SRC-002"],
        ["Entry", "`class Default(WorkerEntrypoint): async def fetch(self, request)` (existing src/entry.py)", "SRC-016"],
        ["ASGI/WSGI", "workers.asgi / workers.wsgi connectors available", "SRC-003"],
        ["Limits (Free)", "10 ms CPU/request, 128 MB memory, 1 s startup, 64 MiB bundle, 50 subrequests", "SRC-004"],
        ["Compatibility flag", "`python_workers` (existing wrangler.jsonc)", "SRC-016"],
    ]) + "\n\nThe local machine requires `uv` and Node (for wrangler). Local verification of the existing entry point was NOT performed in this phase (no pywrangler installed in the sandbox audit).", sources=["SRC-002", "SRC-003", "SRC-004", "SRC-016"], related=["07_SYSTEM_ARCHITECTURE/RUNTIME_COMPATIBILITY.md"])

    doc(IN + "WORKERS_CONFIGURATION.md", "Workers Configuration (proposed)", CFA, f"""
Existing `wrangler.jsonc` (VERIFIED) has name, main, compatibility_date 2026-12-02, `python_workers` flag and observability. Proposed target (NOT applied):
```jsonc
{WRANGLER}
```
`node_modules/wrangler/config-schema.json` path in `$schema` assumes a local wrangler install (no package.json exists in repo - VERIFIED); add package.json with wrangler devDependency or drop `$schema` in implementation.
""", sources=["SRC-016"], related=["17_INFRASTRUCTURE_DEPLOYMENT/SECRETS_AND_BINDINGS.md", "17_INFRASTRUCTURE_DEPLOYMENT/ENVIRONMENT_CONFIGURATION.md"])

    doc(IN + "D1_DEPLOYMENT.md", "D1 Deployment", CFA, f"""
```bash
# Owner-run, only after approval
npx wrangler d1 create zovrena-core-staging
npx wrangler d1 migrations apply zovrena-core-staging --local      # local first
npx wrangler d1 migrations apply zovrena-core-staging --remote --env staging
npx wrangler d1 export zovrena-core --remote --output=backup-$(date +%F).sql   # before prod migrations
npx wrangler d1 migrations apply zovrena-core --remote
```
Rules: MIGRATION_STRATEGY; backups never committed; production migration requires explicit owner approval each time.
""", sources=["SRC-005"], related=["10_DATA_ARCHITECTURE/MIGRATION_STRATEGY.md"])

    doc(IN + "R2_DEPLOYMENT.md", "R2 Deployment", CFA, "```bash\nnpx wrangler r2 bucket create zovrena-media-staging\nnpx wrangler r2 bucket create zovrena-media\n```\nPrivate buckets; no public r2.dev access in MVP; CORS not required when served via Worker. Free allowance SRC-006.", sources=["SRC-006"], related=["10_DATA_ARCHITECTURE/R2_STORAGE_STRATEGY.md"])

    doc(IN + "ENVIRONMENT_CONFIGURATION.md", "Environment Configuration", CFA, tbl(["Variable", "local", "staging", "production"], [
        ["APP_ENV", "local", "staging", "production"],
        ["PROVIDER_MODE", "mock", "mock", "mock (until approvals)"],
        ["CLERK_AUTHORIZED_PARTIES", "http://localhost:8787", "staging origin", "https://zovrena.biz.id (+ ops origin)"],
        ["MARGIN_FLOOR_BPS default", "2000", "2000", "from workspace settings"],
        ["AGENTS_ENABLED", "true (mock)", "true (mock)", "false until MVP-1 approval"],
    ]), related=["07_SYSTEM_ARCHITECTURE/ENVIRONMENT_STRATEGY.md"])

    doc(IN + "SECRETS_AND_BINDINGS.md", "Secrets and Bindings", CFA, tbl(["Name", "Type", "Environments", "Set by"], [
        ["DB", "D1 binding", "staging, production", "wrangler.jsonc"],
        ["AGENT_DB", "D1 binding", "staging, production", "wrangler.jsonc"],
        ["MEDIA", "R2 binding", "staging, production", "wrangler.jsonc"],
        ["AI", "Workers AI binding (optional, disabled)", "-", "Only after approval"],
        ["CLERK_SECRET_KEY / CLERK_JWT_KEY", "secret", "staging, production", "`wrangler secret put` by owner"],
        ["ORDER_TOKEN_SECRET, PII_ENCRYPTION_KEY", "secret", "staging, production", "owner"],
        ["Provider keys", "secret", "-", "only after activation approval"],
    ]) + "\n\nNever echo secrets in terminal history shared with others; never commit `.dev.vars`.", related=["16_SECURITY_GOVERNANCE/SECRET_MANAGEMENT.md"])

    doc(IN + "DOMAIN_AND_DNS.md", "Domain and DNS", CFA, f"""
**No DNS changes in this phase.** Domain zovrena.biz.id is owner-reported (SRC-019); registrar and Cloudflare zone status NOT VERIFIED.

Proposed layout (owner decision):
{tbl(["Host", "Target", "Purpose"], [
    ["zovrena.biz.id", "Store (Worker route or Pages custom domain)", "Customer storefront"],
    ["www.zovrena.biz.id", "Redirect to apex", "Canonical"],
    ["ops.zovrena.biz.id", "Ops SPA", "Internal console (separate origin simplifies CSP/cookies)"],
    ["api.zovrena.biz.id or zovrena.biz.id/api/*", "zovrena-api Worker", "API"],
])}
""", sources=["SRC-019"], related=["17_INFRASTRUCTURE_DEPLOYMENT/SSL_TLS.md"], questions=["Is the zone already on Cloudflare (nameservers)?", "API on subdomain or path?"])

    doc(IN + "SSL_TLS.md", "SSL/TLS", CFA, ul(["Cloudflare Universal SSL for zone (edge certificates) - automatic once zone is active.", "SSL mode Full (strict) not applicable to Workers origins (Workers are the origin).", "HSTS enabled after verifying all subdomains serve HTTPS (start max-age 1 day, then 6 months).", "Minimum TLS 1.2."]), related=["17_INFRASTRUCTURE_DEPLOYMENT/DOMAIN_AND_DNS.md"])

    doc(IN + "DEVELOPMENT_DEPLOYMENT.md", "Development (local) Workflow", CFA, f"""
```bash
uv sync --group dev                 # installs workers-py (pywrangler)
uv run pytest                        # CPython tests (existing 15 pass on 3.12 in audit; pyproject requires >=3.13)
uv run pywrangler dev                # local Worker on http://localhost:8787
curl http://localhost:8787/health
```
Note: pyproject declares `requires-python >= 3.13`; the audit ran tests on CPython 3.12 via plain pytest successfully, but the official toolchain should use 3.13+.
""", sources=["SRC-002", "SRC-016"], related=["18_TESTING_QUALITY/TEST_STRATEGY.md"])

    doc(IN + "STAGING_DEPLOYMENT.md", "Staging Deployment (manual)", CFA, ol(["Owner approval for staging deploy.", "`uv run pytest` green.", "`npx wrangler d1 migrations apply zovrena-core-staging --remote --env staging` (if new migrations, approved).", "`uv run pywrangler deploy --env staging`.", "Smoke: /health, /api/v1/meta, auth-required endpoint returns 401 without token.", "Record version id + commit SHA."]), related=["17_INFRASTRUCTURE_DEPLOYMENT/PRODUCTION_DEPLOYMENT.md"])

    doc(IN + "PRODUCTION_DEPLOYMENT.md", "Production Deployment (manual, BYOK)", CFA, ol(["Explicit owner approval in writing (conversation or approval record).", "Staging verified for the same commit.", "Backup D1 export if migrations.", "Apply migrations (approved).", "`uv run pywrangler deploy` (API Worker) - owner account via API token configured locally or in the BYOK deploy panel.", "Deploy static assets (Pages or Workers assets) if changed.", "Smoke tests; watch logs 30 min.", "Record deployment log entry.", "No GitHub Actions; no automatic deploys."]), related=["16_SECURITY_GOVERNANCE/PRODUCTION_CHANGE_POLICY.md", "17_INFRASTRUCTURE_DEPLOYMENT/ROLLBACK_STRATEGY.md"])

    doc(IN + "ROLLBACK_STRATEGY.md", "Rollback Strategy", CFA, ul(["Code: `npx wrangler rollback` / deployments to previous version (100 most recent versions retained, SRC-004).", "Data: migrations are forward-only; rollback by restore from export or Time Travel (verify availability).", "Feature flags (AGENTS_ENABLED, PROVIDER_MODE, maintenance flag) for fast disable without deploy.", "Rollback decision owner-led; recorded in incident log."]), sources=["SRC-004"], related=["10_DATA_ARCHITECTURE/BACKUP_AND_RECOVERY.md"])

    doc(IN + "COST_AND_QUOTA_GOVERNANCE.md", "Cost and Quota Governance", CFA, tbl(["Resource", "Free allowance", "Monitor", "Action at 80%"], [
        ["Workers requests", "100,000/day", "Dashboard metrics", "Increase caching; owner review"],
        ["Workers CPU", "10 ms/request", "Invocation statuses (exceededCpu)", "Optimize / split steps"],
        ["D1 rows read", "5M/day", "D1 metrics", "Query optimization, caching"],
        ["D1 rows written", "100k/day", "D1 metrics", "Batch/trim writes"],
        ["D1 storage", "5 GB account, 500 MB/DB", "D1 metrics", "Retention cleanup"],
        ["R2", "10 GB-month, 1M A, 10M B ops", "R2 metrics", "Image optimization"],
        ["Cron triggers", "5/account", "-", "Consolidate"],
    ]) + "\n\nCost report: current spend Rp0 (no resources created in this phase). Spending limit feature exists for paid plans (SRC-004).", sources=["SRC-004", "SRC-005", "SRC-006"], related=["07_SYSTEM_ARCHITECTURE/SCALABILITY_STRATEGY.md", "22_DECISION_RECORDS/ADR-009-rp0-first.md"])

    # ---------------- 18 TESTING ----------------
    doc(TQ + "TEST_STRATEGY.md", "Test Strategy", QA, f"""
## Pyramid
{tbl(["Level", "Scope", "Tooling", "Where it runs"], [
    ["Unit", "Domain (margin, scoring, state machines, policies)", "pytest/unittest", "CPython"],
    ["Schema", "Migrations constraints", "sqlite3 (existing tests/test_schema.py)", "CPython"],
    ["Integration", "Repositories + D1 local, R2 local", "pywrangler dev / Miniflare", "Local Worker"],
    ["API/contract", "Handlers vs OpenAPI", "HTTP client against local Worker", "Local Worker"],
    ["Agent workflow", "LangGraph graphs with mock providers", "pytest + MemorySaver; Worker smoke with D1 saver", "Both"],
    ["Security", "Auth, authz matrix, injection, webhook", "pytest + manual", "Both"],
    ["UI/E2E", "Critical flows", "Playwright + axe-core", "Local/staging"],
    ["Performance", "Latency/CPU", "Load tool from dev machine + CF metrics", "Staging"],
])}

## Existing tests (VERIFIED passing: 15 tests, CPython 3.12, 2026-12-02)
test_auth_boundary.py (5), test_domain.py (5), test_schema.py (5).

## Coverage expectations
Domain modules >= 90% line coverage; every FR has >= 1 automated test case (TC-xxx); every AC asserted by behaviour, not file existence. No CI: tests run locally before every commit and before every deploy (owner checklist).
""", sources=["SRC-016"], related=["18_TESTING_QUALITY/RELEASE_QUALITY_GATE.md"])

    doc(TQ + "UNIT_TESTING.md", "Unit Testing", QA, ul(["Margin: existing determinism and zero-price tests; add negative input, rounding half-up, bps conversion, return reserve.", "Product/Supplier/Approval/Order state machines: every allowed and forbidden transition.", "Scoring rubric: thresholds, compliance cap, determinism property test.", "Provider policy: existing default-off and live-denied tests; add validation boundaries (timeout 0/61, retries 4).", "Auth boundary: existing 5 tests; add malformed header, cookie parsing errors.", "Readiness gate: each failing check reported."]), related=["08_BACKEND_ARCHITECTURE/BUSINESS_LOGIC.md"])

    doc(TQ + "INTEGRATION_TESTING.md", "Integration Testing", QA, ul(["Apply all migrations to local D1; run repository tests (CRUD, workspace filters, composite FK errors).", "R2 local: upload/download/delete media with size and mime validation.", "Audit+change atomic batch: inject failure in second statement -> nothing persisted.", "Idempotency table behaviour.", "Fixtures per SEED_AND_FIXTURE_POLICY."]), related=["10_DATA_ARCHITECTURE/SEED_AND_FIXTURE_POLICY.md"])

    doc(TQ + "API_TESTING.md", "API Testing", QA, ul(["Contract tests against OpenAPI for every endpoint in 15_API_CONTRACTS.", "Permission matrix test: for each endpoint x role -> expected 2xx/403/404.", "Error model conformance (code, correlation_id).", "Idempotency: duplicate keys replay; key reuse with different body -> 422.", "Pagination/cursor correctness.", "Storefront never returns non-published products."]), related=["15_API_CONTRACTS/OPENAPI_STRATEGY.md"])

    doc(TQ + "AGENT_WORKFLOW_TESTING.md", "Agent Workflow Testing", QA, "See 12_LANGGRAPH/GRAPH_TESTING.md and 11_AGENTIC_AI/AGENT_EVALUATION.md. Mandatory scenarios for WF-01: happy path, low evidence, budget halt, provider failure, injection fixture, reject, more_evidence loop, cancel while waiting, resume in new process/isolate, apply_decision idempotency, stale offer at resume.", related=["12_LANGGRAPH/GRAPH_TESTING.md"])

    doc(TQ + "SECURITY_TESTING.md", "Security Testing", SEC, tbl(["Test", "Threat", "Method"], [
        ["Token forgery/expiry/azp mismatch", "TM-01", "Unit with generated keys"],
        ["Cross-tenant IDOR on every resource", "TM-02", "API tests"],
        ["Role escalation", "TM-03", "API tests"],
        ["Webhook signature/replay", "TM-04", "Contract tests"],
        ["Prompt injection fixtures", "TM-05", "Graph tests"],
        ["Secret scan before commit", "TM-06", "git grep patterns / gitleaks (free) locally"],
        ["XSS payloads in product/provider content", "TM-10", "E2E"],
        ["Rate limit checks", "TM-09", "Scripted requests on staging"],
    ]), related=["16_SECURITY_GOVERNANCE/THREAT_MODEL.md"])

    doc(TQ + "UI_UX_TESTING.md", "UI/UX Testing", QA, ul(["axe-core automated checks on every screen in E2E.", "Keyboard-only pass for purchase flow and approval flow.", "Responsive snapshots at 360, 768, 1280.", "Copy review against CONTENT_AND_MICROCOPY.", "Usability rounds per USABILITY_TEST_PLAN."]), related=["06_UX_UI_DESIGN/ACCESSIBILITY.md", "06_UX_UI_DESIGN/USABILITY_TEST_PLAN.md"])

    doc(TQ + "END_TO_END_TESTING.md", "End-to-End Testing", QA, tbl(["E2E", "Flow", "Release"], [
        ["E2E-01", "Owner onboarding -> first research -> approve", "MVP-1"],
        ["E2E-02", "Supplier qualification -> approval", "MVP-1"],
        ["E2E-03", "Price change request -> owner approval -> price applied", "MVP-1"],
        ["E2E-04", "Publish product -> visible in storefront", "MVP-2"],
        ["E2E-05", "Browse -> PDP -> cart -> checkout (mock payment)", "MVP-2/Pilot"],
        ["E2E-06", "Checkout -> sandbox payment -> webhook -> paid -> fulfillment -> tracking", "Pilot"],
        ["E2E-07", "Return request -> approval", "Pilot"],
    ]), related=["05_PRODUCT_REQUIREMENTS/USE_CASES.md"])

    doc(TQ + "PERFORMANCE_TESTING.md", "Performance Testing", QA, ul(["Measure CPU ms per route on staging (Free plan 10 ms target for non-agent routes) - NFR-005.", "Storefront p95 latency < 500 ms with cache; ops p95 < 1 s.", "Agent step CPU and wall time per node (spike + staging).", "Lighthouse mobile for store pages (LCP < 2.5 s).", "Keep request volume within free quota during tests."]), related=["05_PRODUCT_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md"])

    acs = ac_index()
    doc(TQ + "ACCEPTANCE_TESTING.md", "Acceptance Testing", QA, "Each FR has a test case TC-xxx covering all its ACs.\n\n" + tbl(["Test case", "FR", "Acceptance criteria covered", "Type"], [
        (tc_for(f[0]), f[0], ", ".join(a for a, fr, _ in acs if fr == f[0]), f[13]) for f in FRS]), related=["05_PRODUCT_REQUIREMENTS/ACCEPTANCE_CRITERIA.md", "23_IMPLEMENTATION_HANDOFF/IMPLEMENTATION_ACCEPTANCE_MATRIX.md"], reqs=[f[0] for f in FRS])

    doc(TQ + "RELEASE_QUALITY_GATE.md", "Release Quality Gate", QA, tbl(["Gate", "Criterion", "Evidence"], [
        ["G1 Tests", "All unit/schema/API/graph tests pass locally (CPython + pywrangler dev)", "Test output attached to release note"],
        ["G2 Coverage", "Domain >= 90%; every Must FR has passing TC", "Coverage report"],
        ["G3 Security", "No open Critical/High; secret scan clean", "Checklist"],
        ["G4 Accessibility", "No axe serious/critical violations", "Report"],
        ["G5 Performance", "NFR-004/005 met on staging", "Metrics screenshot"],
        ["G6 Docs", "README + changed docs updated; ADRs for new decisions", "Diff"],
        ["G7 Approval", "Owner sign-off", "Approval record"],
    ]), related=["05_PRODUCT_REQUIREMENTS/RELEASE_CRITERIA.md"])

    # ---------------- 19 ANALYTICS ----------------
    doc(AN + "ANALYTICS_ARCHITECTURE.md", "Analytics Architecture", "Data Governance Architect", "Events captured server-side (preferred) and minimal client events (page view, add-to-cart) sent to `/api/v1/storefront/events` -> analytics_events (D1) -> daily aggregation (cron WF or lazy) -> analytics tables -> dashboards (SCR-O04, SCR-O20). No third-party trackers in MVP (privacy, Rp0). Cloudflare Web Analytics (free, cookieless) may be used for traffic - availability to verify.", related=["19_ANALYTICS_METRICS/EVENT_TAXONOMY.md"], reqs=["FR-023", "FR-024"])

    doc(AN + "BUSINESS_KPI_FRAMEWORK.md", "Business KPI Framework", PM, tbl(["Tier", "KPI", "Owner", "Cadence"], [
        ["North Star", "Weekly PFO", "Owner", "Weekly"],
        ["Financial", "Contribution margin (Rp, %), product profitability", "Owner", "Weekly"],
        ["Customer", "Conversion rate, AOV, repeat purchase, refund rate", "Owner", "Weekly"],
        ["Operations", "Fulfillment rate, on-time rate, supplier reliability", "Admin", "Daily/weekly"],
        ["Agentic", "Task success, approval rate, provider cost per op", "Owner", "Weekly"],
        ["Acquisition", "CAC where measurable (only if paid acquisition approved)", "Owner", "Monthly"],
    ]), related=["02_PRODUCT_STRATEGY/NORTH_STAR.md"])

    doc(AN + "COMMERCE_METRICS.md", "Commerce Metrics", PM, tbl(["Metric", "Definition", "Formula", "Source"], [
        ["Conversion rate", "Share of storefront sessions with a paid order", "paid_orders / sessions", "analytics_events, orders"],
        ["Average order value (AOV)", "Mean paid order total excl. refunds", "sum(total_minor of paid orders) / count(paid orders)", "orders"],
        ["Contribution margin", "Revenue minus variable costs per order", "sum(price - supplier - shipping - platform - payment - other - return_reserve)", "order_items snapshots"],
        ["Contribution margin %", "", "contribution / revenue", "orders"],
        ["Refund rate", "Share of delivered orders refunded (fully/partially)", "refunded_orders / delivered_orders (window)", "payment_references, returns"],
        ["Return rate", "Share of delivered orders with approved return", "approved_returns / delivered_orders", "return_requests"],
        ["PFO", "See NORTH_STAR.md", "count(delivered, not refunded in window, contribution > 0)", "orders"],
    ]), related=["02_PRODUCT_STRATEGY/NORTH_STAR.md"])

    doc(AN + "CUSTOMER_METRICS.md", "Customer Metrics", PM, tbl(["Metric", "Definition / formula"], [
        ["Repeat purchase rate (90d)", "customers with >= 2 paid orders within 90 days of first order / customers with first order in cohort"],
        ["Customer acquisition cost (CAC)", "approved marketing spend in period / new customers in period (only when spend exists)"],
        ["Support contact rate", "tickets / paid orders"],
        ["First response time", "median(first reply at - ticket created at)"],
        ["CSAT (optional)", "share of 4-5 ratings in post-resolution survey"],
    ]), related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_LIFECYCLE.md"])

    doc(AN + "PRODUCT_METRICS.md", "Product Metrics", PM, tbl(["Metric", "Definition"], [
        ["Product profitability", "Sum of contribution per SKU per period"],
        ["PDP-to-cart rate", "add_to_cart / pdp_views per SKU"],
        ["Stale offers in published catalog", "count(published products with stale offer) - target 0"],
        ["Research-to-decision time", "median(approval decided_at - research created_at)"],
        ["SKU kill rate", "retired SKUs / published SKUs per quarter"],
    ]), related=["02_PRODUCT_STRATEGY/PRODUCT_LIFECYCLE.md"])

    doc(AN + "SUPPLIER_METRICS.md", "Supplier Metrics", PM, tbl(["Metric", "Definition"], [
        ["Fulfillment rate", "orders shipped by supplier / orders forwarded"],
        ["On-time ship rate", "shipped within promised lead time / shipped"],
        ["On-time delivery", "delivered by ETA / delivered"],
        ["Defect rate", "returns with reason defective / delivered"],
        ["Price stability", "count of cost changes > 5% per 30 days"],
        ["Supplier reliability score", "weighted: 40% on-time ship, 30% defect (inverse), 20% fulfillment rate, 10% responsiveness"],
    ]), related=["01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md"])

    doc(AN + "AGENT_METRICS.md", "Agent Metrics", "AI Systems Architect", tbl(["Metric", "Definition"], [
        ["Agent task success", "runs completed (not failed/halted) / runs started, per workflow"],
        ["Human approval rate", "approved / decided approvals originating from agent recommendations"],
        ["Recommendation agreement", "recommendation == human decision / decided"],
        ["Provider cost per operation", "sum(est_cost_minor) / runs (unknown pricing reported separately)"],
        ["Evidence rejection rate", "rejected evidence / collected evidence"],
        ["Draft acceptance (WF-04/05)", "drafts sent/published with minor or no edits / drafts produced"],
        ["Unapproved spend", "must be Rp0"],
    ]), related=["11_AGENTIC_AI/AGENT_EVALUATION.md"])

    doc(AN + "FUNNEL_ANALYSIS.md", "Funnel Analysis", PM, "```mermaid\nflowchart LR\n  A[session_started] --> B[pdp_viewed] --> C[cart_item_added] --> D[checkout_started] --> E[order_created] --> F[payment_succeeded] --> G[order_delivered] --> H[not refunded = PFO]\n```\nBreakdowns: channel (utm/referrer), category, device. Drop-off review weekly.", related=["19_ANALYTICS_METRICS/EVENT_TAXONOMY.md"], reqs=["FR-024"])

    doc(AN + "EVENT_TAXONOMY.md", "Event Taxonomy", "Data Governance Architect", tbl(["Event", "Source", "Key properties", "PII"], [
        ["session_started", "client", "anonymous_id_hash, referrer, utm_*", "No"],
        ["pdp_viewed", "client/server", "product_id, variant_id", "No"],
        ["search_performed", "server", "query (truncated), results_count", "No"],
        ["cart_item_added", "server", "variant_id, qty", "No"],
        ["checkout_started", "server", "cart_value_minor", "No"],
        ["order_created", "server", "order_id, total_minor", "No (ids only)"],
        ["payment_succeeded / payment_failed", "server", "order_id, method", "No"],
        ["order_shipped / order_delivered", "server", "order_id, supplier_id", "No"],
        ["return_requested / refund_approved", "server", "order_id, reason_code", "No"],
        ["research_started / research_completed", "server", "run_id, score", "No"],
        ["approval_decided", "server", "approval_id, type, decision", "No"],
        ["provider_called", "server", "provider_id, units, est_cost_minor", "No"],
    ]) + "\n\nNaming: object_action, snake_case, past tense.", related=["08_BACKEND_ARCHITECTURE/EVENT_MODEL.md"])

    doc(AN + "DASHBOARD_REQUIREMENTS.md", "Dashboard Requirements", PM, tbl(["Dashboard", "Widgets", "Screen", "Requirement"], [
        ["Executive", "PFO (week, provisional), contribution %, refund rate, on-time %, pending approvals, stale offers, agent success, provider spend", "SCR-O04", "FR-023"],
        ["Funnel", "Stage counts + conversion, by channel/category", "SCR-O20", "FR-024"],
        ["Product profitability", "Top/bottom SKUs by contribution", "SCR-O20", "FR-024"],
        ["Supplier scorecard", "Reliability metrics per supplier", "SCR-O20", "FR-024"],
        ["Agent", "Runs by status, approval rate, cost", "SCR-O15/O20", "FR-018, FR-040"],
    ]), related=["06_UX_UI_DESIGN/WIREFRAME_SPECIFICATIONS.md"], reqs=["FR-023", "FR-024"])

    # ---------------- 20 OPERATIONS ----------------
    common_q = []
    doc(OP + "COMMERCE_OPERATIONS.md", "Commerce Operations", POS, tbl(["Cadence", "Task", "Role", "Tool/screen", "Agent support"], [
        ["Daily", "Review approval queue", "Owner", "SCR-O17", "-"],
        ["Daily", "Check stale offers and exceptions", "Operator", "SCR-O05, SCR-O19", "WF-06, WF-08"],
        ["Daily", "Forward paid orders to suppliers; enter AWB", "Operator", "SCR-O18, SCR-O19", "-"],
        ["Daily", "Answer tickets", "Operator", "SCR-O18", "WF-05 drafts"],
        ["Weekly", "PFO & margin review", "Owner", "SCR-O04", "-"],
        ["Weekly", "Research pipeline review", "Owner + operator", "SCR-O08", "WF-01"],
        ["Monthly", "Category/SKU keep-fix-kill; supplier scorecards; cost report", "Owner", "SCR-O20, SCR-O21", "-"],
    ]) + "\n\nAgents never replace accountability: every task above has a named human role.", related=["01_BRAND_BUSINESS/COMMERCE_OPERATING_MODEL.md"])

    doc(OP + "PRODUCT_OPERATIONS.md", "Product Operations", POS, ol(["Create candidate or research request.", "Review WF-01 output; verify evidence links open and are relevant.", "Order sample if approved (owner budget).", "Create variants, upload real photos, generate content draft (WF-04), edit.", "Request publication; owner approves.", "Monitor PDP conversion, complaints; pause on issues.", "Monthly keep/fix/kill."]), related=["02_PRODUCT_STRATEGY/PRODUCT_LIFECYCLE.md"], reqs=["FR-006", "FR-008", "FR-017", "FR-039"])

    doc(OP + "SUPPLIER_OPERATIONS.md", "Supplier Operations", POS, ol(["Desk research (no contact) -> candidate supplier record.", "Owner approves contact.", "Collect terms, sample, test order; fill qualification checklist.", "Owner/admin decision.", "Refresh offers at least every 72 h for published SKUs (manual or approved provider).", "Monthly scorecard; pause suppliers below threshold; keep backup supplier."]), related=["01_BRAND_BUSINESS/SUPPLIER_STRATEGY.md"], reqs=["FR-011", "FR-012", "FR-013"])

    doc(OP + "ORDER_OPERATIONS.md", "Order Operations", POS, f"""
```mermaid
stateDiagram-v2
  [*] --> pending_payment
  pending_payment --> paid: verified webhook
  pending_payment --> cancelled: expired
  paid --> processing: forwarded to supplier
  processing --> shipped: AWB entered
  shipped --> delivered
  delivered --> completed: return window closed
  paid --> cancellation_requested: (approval required)
  cancellation_requested --> refunded: owner approves refund
  delivered --> return_requested
  return_requested --> refunded: owner approves
  return_requested --> completed: rejected after review
```
SLA (proposal): forward paid orders to supplier within 4 business hours; AWB within 1 business day.
""", related=["15_API_CONTRACTS/ORDER_API.md"], reqs=["FR-025", "FR-032", "FR-033"])

    doc(OP + "FULFILLMENT_OPERATIONS.md", "Fulfillment Operations", POS, ul(["Forward order with ZOVRENA packing slip; confirm supplier acceptance.", "Enter courier and AWB; system builds tracking link.", "WF-08 flags: no AWB in 24 h after processing, no delivery 48 h past ETA, damage reports.", "Exception handling: contact supplier/courier, notify customer with new ETA, escalate to admin after 48 h.", "Record root cause in fulfillment exception_code for supplier metrics."]), related=["01_BRAND_BUSINESS/FULFILLMENT_STRATEGY.md"], reqs=["FR-026"])

    doc(OP + "CUSTOMER_SUPPORT_OPERATIONS.md", "Customer Support Operations", POS, ul(["Channels: support form (ticket), email; WhatsApp only if configured with consent rules.", "First response <= 1 business day; resolution target 3 business days.", "Use WF-05 draft; operator verifies facts (order status) and edits; never promise refunds without approval.", "Tag tickets (delivery, defect, question, return) for analytics.", "Escalation: admin for unresolved > 2 days; owner for refunds."]), related=["04_CUSTOMER_EXPERIENCE/CUSTOMER_SUPPORT_JOURNEY.md"], reqs=["FR-036", "FR-038"])

    doc(OP + "REFUND_AND_RETURN_OPERATIONS.md", "Refund and Return Operations", POS, tbl(["Step", "Who", "Rule"], [
        ["Receive request", "System", "Ticket + return_request; outside_window flagged"],
        ["Review evidence (photos)", "Operator", "Within 1 business day"],
        ["Decide eligibility", "Operator proposes", "Policy (defect/wrong item/missing)"],
        ["Approve refund", "Owner", "Always human (BR-R09)"],
        ["Execute refund", "Owner (payment dashboard) or approved adapter", "Amount <= paid; audit"],
        ["Supplier claim", "Operator", "Per supplier terms"],
    ]) + "\n\nPolicy draft (proposal, legal review needed): 7 days after delivery for defective/wrong/missing items; change-of-mind returns not accepted in pilot unless required by law.", related=["04_CUSTOMER_EXPERIENCE/POST_PURCHASE_EXPERIENCE.md"], reqs=["FR-037"], questions=["Final return policy and legal check."])

    doc(OP + "INCIDENT_OPERATIONS.md", "Incident Operations", POS, "Operational runbooks for: site down (rollback), payment status mismatch (freeze fulfillment, reconcile with provider dashboard), data exposure (kill switch, rotate secrets, legal notification), provider cost spike (kill switch), supplier failure (pause SKUs, notify customers). Process: 16_SECURITY_GOVERNANCE/INCIDENT_RESPONSE.md.", related=["16_SECURITY_GOVERNANCE/INCIDENT_RESPONSE.md"])

    doc(OP + "ADMIN_OPERATIONS.md", "Admin Operations", POS, ul(["Member lifecycle: invite, role review monthly, suspend on departure same day.", "Settings changes logged and reviewed.", "Audit log review weekly (denials, role changes, provider changes).", "Backup export weekly during pilot (owner).", "Secret rotation every 6 months or on suspicion."]), related=["16_SECURITY_GOVERNANCE/AUDIT_LOGGING.md"], reqs=["FR-003", "FR-022", "FR-027"])

    doc(OP + "OWNER_CONTROL_PLAYBOOK.md", "Owner Control Playbook", POS, tbl(["Control", "How", "Frequency"], [
        ["Approve/reject sensitive actions", "SCR-O17 approval queue", "Daily"],
        ["Stop all agents", "Settings: AGENTS_ENABLED=false (var) or 'agents off' toggle", "Emergency"],
        ["Stop a provider", "SCR-O21 kill switch", "Emergency"],
        ["Approve spend", "Provider activation / plan upgrade approvals with caps", "As needed"],
        ["Deploy", "Manual BYOK deploy after checklist", "Per release"],
        ["Migrate DB", "Manual after backup", "Per release"],
        ["Review cost", "Cloudflare dashboard + provider usage", "Monthly"],
        ["Review business", "PFO, margin, refunds, supplier scorecards", "Weekly"],
        ["Rotate secrets", "wrangler secret put", "6-monthly / incident"],
    ]), related=["16_SECURITY_GOVERNANCE/HUMAN_APPROVAL_POLICY.md"])
