# Provider gateway & live adapters (actual, 2026-12-03)

Code: `src/zovrena/providers/{contracts,registry,gateway,adapters,http,store,mock}.py`, API `src/zovrena/http/providers_api.py`.
Tests: `tests/test_provider_gateway.py`, `tests/test_live_providers.py`, `tests/test_provider_api.py` (fake transport, no network).

## Live adapters (official REST APIs, verified against docs 2026-12-03)
| provider_id | Endpoint | Auth | Capability | Free allowance (verified) | ZOVRENA limit |
|---|---|---|---|---|---|
| tinyfish_search | GET https://api.search.tinyfish.ai | `X-API-Key` | web_search | 12,000 req/day (Hobby) | 300/day |
| tavily | POST https://api.tavily.com/search (`search_depth=basic`, 1 credit) | `Authorization: Bearer` | web_search | 1,000 credits/month | 25/day, 800/month |
| serpapi | GET https://serpapi.com/search.json | `api_key` param | web_search | not verified (no key) | 5/day, 200/month |
| tinyfish_fetch | POST https://api.fetch.tinyfish.ai | `X-API-Key` | web_extraction | 1,000 URLs/day | 100/day |
| firecrawl | POST https://api.firecrawl.dev/v2/scrape | `Authorization: Bearer` | web_extraction | plan credits (1/scrape) | 20/day, 300/month |
| tinyfish_agent | — | — | browser_automation | **paid wallet** | never enabled (NOT_IMPLEMENTED) |

Order inside a capability = preference (TinyFish first because its free allowance is largest).

## Gating (all required for live)
1. Policy `enabled` + `mode=live` (registry). 2. Worker var `PROVIDERS_LIVE_ENABLED=true`. 3. `PROVIDERS_KILL_SWITCH` not set and
provider not disabled by the owner (`provider_controls`). 4. Adapter implemented. 5. Secret present (Cloudflare Worker secret).
Otherwise: deterministic mock, labelled as mock. Once any live provider was eligible and all eligible ones failed, the call **fails**
(no silent mock data).

## Persistence (migration 0004)
- `provider_calls`: every call (provider, capability, mode, outcome, attempts, latency, safe error code, denial reasons,
  workspace, correlation id, run id, purpose). Never secrets, headers or raw bodies.
- `provider_usage_daily`: atomic UPSERT counter per provider/UTC day (daily + monthly quota).
- `provider_controls`: owner kill switch and lower daily limit per provider (owner can only lower code limits).

## States
`NOT_IMPLEMENTED` · `IMPLEMENTED` (no global flag) · `PENDING_CREDENTIAL` · `CONNECTED` (ready, no live call yet) ·
`LIVE` (last live call succeeded) · `DEGRADED` (last live call failed) · `DISABLED`.

## API
- `GET /workspaces/{ws}/providers` (agents.read), `GET /provider-calls`
- `PATCH /providers/{id}` `{enabled, daily_limit}` and `POST /providers/{id}/test` (owner, settings.write)
- `POST /research/search` `{query, provider_id?, max_results}` and `POST /research/extract` `{url}` (research.run)
- `POST /api/v1/internal/providers/{id}/verify` with header `x-ops-token` = secret `OPS_VERIFY_TOKEN` (404 otherwise)

## Not implemented (honest)
AI model (chat/structured output), image/video generation, payment gateway, shipping API, marketplace API, supplier catalog API.
