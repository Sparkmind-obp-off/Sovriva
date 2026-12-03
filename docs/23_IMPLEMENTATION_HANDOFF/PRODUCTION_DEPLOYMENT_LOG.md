# ZOVRENA Production Rollout Log

**Date:** 2026-12-02  
**Target:** Cloudflare account production / APAC  
**Status:** D1 schema applied; initial Python Worker version deployed; public HTTP runtime check remains unverified from the execution environment.

## D1 database

- Name: `zovrena-production`
- ID: `98514f34-c37f-49d4-9cbb-233451938e12`
- Primary location: APAC
- Read replication: disabled
- Created: 2026-12-02
- Initial migration: `migrations/0001_commerce_core.sql`
- Migration tracking table: `d1_migrations`
- Recorded migration: `0001_commerce_core.sql`

The migration created eight application tables:
- `workspaces`
- `workspace_members`
- `categories`
- `suppliers`
- `products`
- `supplier_offers`
- `approval_requests`
- `audit_events`

It also created ten application indexes. D1's reserved `_cf_KV` table is platform-managed and is not an application table.

The schema was applied using the Cloudflare D1 API after confirming that no application tables existed. The Wrangler-compatible `d1_migrations` ledger was then created and populated with the exact migration filename, so future Wrangler migration checks can recognize this migration as applied. The migration SQL in the repository remains the source of truth.

## Worker deployment

- Worker: `zovrena-api`
- Entrypoint: `src/entry.py`
- Runtime: Python Workers
- Compatibility date: `2026-12-02`
- Compatibility flags: `python_workers`, `disable_python_external_sdk`
- D1 binding: `DB` -> `zovrena-production`
- workers.dev: enabled
- Worker version: `ddfbe993-062e-4499-aced-8256fdc369a1`
- Deployment: `229ff47e-1d3e-4ddb-a138-6daa3947a5b1`
- Traffic allocation: 100%

The external Python Workers SDK import was rejected on the first upload because no vendored `workers` SDK package was present. The successful upload used Cloudflare's `disable_python_external_sdk` compatibility flag as suggested by the runtime validation error. The same flag is recorded in `wrangler.jsonc` to keep repository configuration aligned with the deployed Worker.

## Runtime endpoints

- `GET /health`: checks the D1 binding and presence of all eight expected application tables.
- `GET /api/v1/meta`: returns product and runtime metadata; explicitly reports authentication as not configured.
- Other paths: 404.

The Worker intentionally exposes no catalogue mutations, supplier actions, customer messaging, checkout, payment, marketplace publishing, or other consequential business actions. External providers remain mock-only.

## Verification

Confirmed through Cloudflare API:
- D1 database exists in APAC.
- All eight application tables and ten application indexes are present.
- `d1_migrations` contains `0001_commerce_core.sql`.
- Worker script exists with the intended D1 binding.
- Worker version was uploaded and a 100% deployment is recorded.
- workers.dev subdomain is enabled for this Worker.

A direct HTTP request from the isolated execution environment returned Cloudflare error 1010 (HTTP 403) for both public endpoints. This does not establish whether the endpoints fail for ordinary visitors; it means public runtime behavior could not be independently verified from that network. Do not mark the health endpoint as verified until it is opened from a normal browser or another permitted network and returns the expected JSON.

## Guardrails

- No paid resource, paid plan, or billing change was made.
- No supplier was contacted.
- No external provider was enabled.
- No production data records were seeded.
- No marketplace listing, customer message, order, payment, refund, or shipment was created.
- No DNS record or custom domain route was changed.

---

## 2026-12-02 — Phase 1 deployment (Clerk authentication)

- Method: BYOK, `wrangler deploy` (wrangler 4.170.0) with the owner's Cloudflare API token, account `a167a50f1272635d3c1145aab3cd8f98`.
- Commit: `7ee2169` (merge of PR #6) on `main`.
- Worker version: `ae41423b-4c0d-4e41-9bdb-208f45171d67`; URL `https://zovrena-api.sparkmind-support.workers.dev`.
- D1: `wrangler d1 migrations list --remote` → no migrations to apply (schema unchanged, no data written).
- Vars: `APP_ENV=production`, `CLERK_PUBLISHABLE_KEY=pk_live_…` (public), `CLERK_AUTHORIZED_PARTIES=https://app.zovrena.biz.id`, `OWNER_CLERK_USER_IDS=""` (workspace creation disabled until owner sets it). No secrets set.

Live verification (curl from sandbox):
- `GET /health` → 200 `status: ok, database: connected` (previously 503 `database: unavailable`; JsProxy bug fixed).
- `GET /api/v1/meta` → 200 `authentication: clerk, authentication_ready: true`.
- `GET /api/v1/auth/config` → 200 public values only.
- `GET /api/v1/me` without token → 401 `auth.session_required`; forged token → 401.
- `/sign-in`, `/app`, `/app/static/app.js` → 200.

Not done (requires explicit owner approval): custom domain `app.zovrena.biz.id` (DNS change). Until then browser sign-in on workers.dev is rejected by Clerk Production (origin check), by design.

---

## 2026-12-03 — Commerce OS deployment (storefront, ops console, LangGraph agents)

Method: BYOK, `uv run pywrangler deploy` (workers-py 1.17.9, wrangler 4.170.0), account `a167a50f1272635d3c1145aab3cd8f98`, Worker `zovrena-api`, route `app.zovrena.biz.id`.

### Database (D1 `zovrena-production`, id `98514f34-c37f-49d4-9cbb-233451938e12`)
- Identity checked with `wrangler d1 list`; it matches `wrangler.jsonc`.
- Before the migration: only `0001_commerce_core.sql` was applied. All 8 domain tables had 0 rows.
- Review: `0002_commerce_os.sql` has 38 statements: 17 `ALTER TABLE … ADD COLUMN`, 11 `CREATE TABLE`, 10 `CREATE INDEX`. It has no DROP, DELETE, UPDATE or REPLACE.
- Backup: `wrangler d1 export --remote` produced `zovrena-production_pre0002_2026-12-03T090259Z.sql`, sha256 `2353ed500183eca26587fc059f1d2494007c751cac40186a77258ba7f5e82827`. The file is stored outside git in the sandbox and in AI Drive.
- Backup check: the export was restored into a fresh SQLite database (`integrity_check` = ok), and 0002 was applied to that restored copy (ok).
- Time Travel bookmark before the migration: `00000008-00000000-00005136-c9c87832000518ae16b9fcac127bbf52`.
- Applied: `wrangler d1 migrations apply --remote`. 39 commands ran; status ✅.
- After the migration: 22 tables, including all 11 new tables and the new `products`/`suppliers` columns. `d1_migrations` lists 0001 and 0002. Row counts did not change (all 0).

### Runtime fixes found only in the real Pyodide runtime (`pywrangler dev`)
1. `langgraph==1.2.25` cannot be resolved against the Pyodide index, because `ormsgpack` has no Pyodide wheel. Pinned instead: `langgraph==0.4.3` and `langchain-core==0.3.86`. LangGraph and LangChain are imported lazily, only when an agent runs.
2. The workers SDK 1.9.x wraps env bindings. D1 proxies were destroyed mid-iteration and mid-batch, so `/health` reported `database: unavailable` and every write returned 500. The adapter now uses the raw binding (`binding._binding`) and converts the row list itself.
3. CSP: Clerk Protect probes `*.client.protect.clerk.com` on ports 8443, 18443, 2082 and 992. Added `https://*.protect.clerk.com:*`. Verified in a browser: no CSP violations remain on `/` or `/sign-in`.
4. The ops console order and product detail views read `d.order` instead of `res.data.order`. Fixed.

### Versions
| Version ID | Contents |
|---|---|
| `e048fdef-fb46-42cc-8c71-cc6ff151944d` | Commerce OS + D1 adapter fix |
| `0130c295-07e5-449e-bbd1-bafc79090c29` | CSP fix for Protect ports |
| `da6d0b80-23a4-4754-8c3d-2d1924faaaa2` | **current** — console detail-view fix (startup 675 ms, bundle 22.4 MB / gzip 5.3 MB) |

### Verification
- Unit/integration tests: `python3 -m pytest -q` → 122 passed (91 subtests).
- Local real-runtime E2E (`pywrangler dev` + local D1 + test JWKS): ops flow 19/19, storefront flow 15/15, including all 6 LangGraph workflows executed inside Pyodide.
- Browser (Playwright Chromium, against the local real runtime, with Clerk replaced by a test session shim): 40/40, covering storefront browse/search/PDP/cart/checkout/order/profile, mobile at 390 px, all 13 console menus, forms, an agent run, non-member access denial and the signed-out redirect.
- Live `app.zovrena.biz.id`: `/health` 200 `schema 0002_commerce_os`; `/api/v1/me`, `/api/v1/workspaces/*`, `/api/v1/store/me/orders` and agent POST all return 401 without a session; all storefront and console pages and assets return 200; `/api/v1/store/info` returns `enabled:false, reason:not_configured` (intentional setup state).
- **Not verified:** a real Google sign-in. The agent cannot complete the interactive OAuth flow, so the owner must test it.

### Guardrails
No paid resource, billing change, DNS change, supplier contact, payment, refund or marketplace action was made. No production business data was seeded. `OWNER_CLERK_USER_IDS` stays empty. `STOREFRONT_WORKSPACE_ID` is not set.

## Release 2 — 2026-12-03 (agent hardening + real providers)
- Git: `main` fast-forwarded to `d8e70f4`, then `5226256` (PROVIDERS_LIVE_ENABLED var).
- Backup before migration: `wrangler d1 export --remote` → `zovrena-production-pre-release2-20261203T155148Z.sql`
  (21 tables, migrations 0001–0002, restore into SQLite verified; kept in the operator sandbox, not in git).
- Remote migrations applied: `0003_agent_checkpoints.sql`, `0004_provider_operations.sql` (additive only).
  Production data before migration: 0 workspaces / 0 products / 0 orders (nothing to lose; unchanged).
- Deploy: `uv run pywrangler deploy` (wrangler 4.170.0) → version `091680fd-9e3f-4b2f-8aa0-e6a238abd912`;
  secrets added afterwards (each `secret put` creates a version) → current `6e8f276c-af8a-404e-ba03-883f5f9dca28`.
  Bundle 22,454 KiB / gzip 5,342 KiB, startup 1,849 ms.
- Worker secrets (names only): TINYFISH_API_KEY, TAVILY_API_KEY, FIRECRAWL_API_KEY, OPS_VERIFY_TOKEN.
- Production checks: `/health` ok (schema 0004, provider_mode live); storefront/console pages 200; `/api/v1/me` and
  workspace routes 401 without token; internal verify 404 without token; CSP/HSTS/nosniff headers present.
- Live provider verification against production (via token-protected verify endpoint, persisted in `provider_calls`):
  tinyfish_search ok 473 ms · tavily ok 474 ms · tinyfish_fetch ok 506 ms · firecrawl ok 685 ms · serpapi denied (no key).
- Rollback: `npx wrangler rollback da6d0b80-23a4-4754-8c3d-2d1924faaaa2` (previous code ignores the additive tables/columns).
  Kill switch without redeploy of code: set var `PROVIDERS_KILL_SWITCH=true` or disable a provider in /app/providers.
