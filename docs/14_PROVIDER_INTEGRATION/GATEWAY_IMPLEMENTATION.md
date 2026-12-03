# Provider gateway (actual, 2026-12-03)

Code: `src/zovrena/providers/{contracts,registry,gateway,mock}.py`. Tests: `tests/test_provider_gateway.py`.

## Contract
- **Request and result:** `ProviderRequest(capability, query, max_results)` produces a `ProviderResult(provider_id, capability, items, source_count, mode)`.
- **Errors:** every failure is normalized to `ProviderError(code, retryable)`. The codes are:
  - `timeout`
  - `rate_limited`
  - `upstream`
  - `auth`
  - `invalid_request`
  - `invalid_response`
  - `quota_exceeded`
  - `quota_not_configured`
  - `capability_unavailable`
- **Capabilities:** each one is declared separately:
  - `chat`
  - `structured_output`
  - `web_search`
  - `web_extraction`
  - `browser_automation`
  - `image_generation`
  - `video_generation`

## Live gating
Live execution happens only when **all** of the following hold. Otherwise the gateway uses the mock and audits the reason.
1. The registry policy is `enabled=True` and `mode=live`. The shipped registry is all disabled and mock.
2. The global `live_allowed` flag is on. The Worker hard-codes `False`; there is no env switch.
3. The kill switch is off.
4. A live adapter implementation is registered. **None ship today.**
5. The adapter's secret (a Cloudflare secret name) is present. It is passed only to the adapter and never logged.

When live runs:
- A quota counter and `daily_request_limit > 0` are mandatory. Each attempt counts toward the quota.
- Calls are wrapped in `asyncio.wait_for(timeout)`.
- Retryable errors get bounded retries (`max_retries` ≤ 3) with exponential backoff.
- The result's type, provider id and mode are validated.
- Raw exception text is never propagated.

## Readiness
| Provider | Capability | Policy | Live adapter | Mock |
|---|---|---|---|---|
| tavily | web_search | disabled/mock | not implemented | `mock_search` |
| serpapi | web_search | disabled/mock | not implemented | `mock_search` |
| firecrawl | web_extraction | disabled/mock | not implemented | `mock_extraction` (contract fixture; no workflow uses it yet) |
| tinyfish | browser_automation | disabled/mock | not implemented | none → `capability_unavailable` |
| chat / structured_output / image / video | — | no policy | not implemented | none |

Provider output is untrusted:
- Search results become `HYPOTHESIS - not evidence` items.
- A test shows that a prompt-injection-style search result cannot change the margin, score or decision.

## Before enabling a live provider (owner approval required)
1. Verify cost and free quota.
2. Implement the adapter using `js.fetch` (verified in Pyodide), and test it with fixtures.
3. Add a D1-backed daily request counter.
4. Set the secret with `wrangler secret put`.
5. Make an explicit code change for `live_allowed`.
