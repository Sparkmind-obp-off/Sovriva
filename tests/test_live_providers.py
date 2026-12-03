"""Real provider adapters (fake transport, no network), D1 quota, persistent audit, no silent mock fallback."""
import json
import sqlite3
import unittest
from pathlib import Path

from zovrena.infra.db import SqliteDatabase
from zovrena.providers.adapters import (FirecrawlScrapeAdapter, SerpApiSearchAdapter, TavilySearchAdapter,
                                        TinyFishFetchAdapter, TinyFishSearchAdapter, make_live_adapters)
from zovrena.providers.contracts import Capability, ProviderError, ProviderMode, ProviderPolicy, ProviderRequest
from zovrena.providers.gateway import ProviderGateway, search_hypotheses
from zovrena.providers.registry import ProviderRegistry
from zovrena.providers.store import D1Quota, audit_sink, load_controls

MIGRATIONS = sorted((Path(__file__).parents[1] / "migrations").glob("*.sql"))
SEARCH = ProviderRequest(capability=Capability.WEB_SEARCH, query="botol stainless", max_results=3)
EXTRACT = ProviderRequest(capability=Capability.WEB_EXTRACTION, query="https://example.com/p")
SECRET = "sk-test-SECRET-value-123"


class FakeTransport:
    def __init__(self, *responses):
        self.responses, self.calls = list(responses), []

    async def __call__(self, method, url, headers, body):
        self.calls.append({"method": method, "url": url, "headers": headers, "body": body})
        status, payload = self.responses.pop(0) if self.responses else (200, {})
        return status, payload if isinstance(payload, str) else json.dumps(payload)


class AdapterParsingTests(unittest.IsolatedAsyncioTestCase):
    async def test_tavily_request_and_normalization(self):
        t = FakeTransport((200, {"results": [{"title": "A", "url": "https://a.id/x", "content": "isi", "published_date": "2026-11-01"},
                                              {"title": "bad", "url": "javascript:alert(1)"}]}))
        r = await TavilySearchAdapter(t).execute(SEARCH, secret=SECRET)
        call = t.calls[0]
        self.assertEqual((call["method"], call["url"]), ("POST", "https://api.tavily.com/search"))
        self.assertEqual(call["headers"]["Authorization"], f"Bearer {SECRET}")
        self.assertEqual((call["body"]["search_depth"], call["body"]["country"]), ("basic", "indonesia"))  # 1 credit
        self.assertEqual(len(r.items), 1)
        self.assertEqual(r.items[0]["source_domain"], "a.id")
        self.assertTrue(r.items[0]["label"].startswith("HYPOTHESIS"))
        self.assertEqual(r.mode, ProviderMode.LIVE)

    async def test_tinyfish_search_uses_get_and_api_key_header(self):
        t = FakeTransport((200, {"query": "q", "results": [{"position": 1, "site_name": "shopee.co.id", "title": "T",
                                                             "snippet": "S", "url": "https://shopee.co.id/x"}], "total_results": 1}))
        r = await TinyFishSearchAdapter(t).execute(SEARCH, secret=SECRET)
        call = t.calls[0]
        self.assertEqual(call["method"], "GET")
        self.assertTrue(call["url"].startswith("https://api.search.tinyfish.ai/?"))
        self.assertIn("location=ID", call["url"])
        self.assertEqual(call["headers"]["X-API-Key"], SECRET)
        self.assertEqual(r.items[0]["url"], "https://shopee.co.id/x")

    async def test_serpapi_maps_organic_results(self):
        t = FakeTransport((200, {"organic_results": [{"title": "T", "link": "https://x.id", "snippet": "s"}]}))
        r = await SerpApiSearchAdapter(t).execute(SEARCH, secret=SECRET)
        self.assertIn("serpapi.com/search.json", t.calls[0]["url"])
        self.assertEqual(r.items[0]["url"], "https://x.id")

    async def test_firecrawl_scrape_v2(self):
        t = FakeTransport((200, {"success": True, "data": {"markdown": "# Judul\nisi",
                                                           "metadata": {"title": "Judul", "url": "https://example.com/p"}}}))
        r = await FirecrawlScrapeAdapter(t).execute(EXTRACT, secret=SECRET)
        self.assertEqual(t.calls[0]["url"], "https://api.firecrawl.dev/v2/scrape")
        self.assertEqual(t.calls[0]["body"]["formats"], ["markdown"])
        self.assertEqual(r.items[0]["title"], "Judul")
        self.assertTrue(r.items[0]["label"].startswith("EXTRACTED"))

    async def test_tinyfish_fetch_success_and_per_url_error(self):
        ok = FakeTransport((200, {"results": [{"url": "https://example.com/p", "final_url": "https://example.com/p",
                                               "title": "T", "text": "x" * 25000}], "errors": []}))
        r = await TinyFishFetchAdapter(ok).execute(EXTRACT, secret=SECRET)
        self.assertEqual(ok.calls[0]["body"], {"urls": ["https://example.com/p"], "format": "markdown"})
        self.assertTrue(r.items[0]["truncated"])
        self.assertEqual(len(r.items[0]["content"]), 20000)
        bad = FakeTransport((200, {"results": [], "errors": [{"url": "u", "error": "bot_blocked"}]}))
        with self.assertRaises(ProviderError) as ctx:
            await TinyFishFetchAdapter(bad).execute(EXTRACT, secret=SECRET)
        self.assertEqual(ctx.exception.code, "upstream")

    async def test_extraction_rejects_non_https_before_network(self):
        t = FakeTransport()
        for url in ("http://example.com", "file:///etc/passwd", "https://"):
            with self.subTest(url=url), self.assertRaises(ProviderError):
                await FirecrawlScrapeAdapter(t).execute(ProviderRequest(Capability.WEB_EXTRACTION, url), secret=SECRET)
        self.assertEqual(t.calls, [])

    async def test_http_status_mapping(self):
        for status, code, retryable in ((401, "auth", False), (402, "quota_exceeded", False), (429, "rate_limited", False),
                                        (500, "upstream", True), (400, "invalid_request", False)):
            with self.subTest(status=status):
                with self.assertRaises(ProviderError) as ctx:
                    await TavilySearchAdapter(FakeTransport((status, "boom " + SECRET))).execute(SEARCH, secret=SECRET)
                self.assertEqual((ctx.exception.code, ctx.exception.retryable), (code, retryable))
                self.assertNotIn(SECRET, str(ctx.exception))

    async def test_non_json_response_is_invalid(self):
        with self.assertRaises(ProviderError) as ctx:
            await TavilySearchAdapter(FakeTransport((200, "<html>"))).execute(SEARCH, secret=SECRET)
        self.assertEqual(ctx.exception.code, "invalid_response")


class D1Case(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        for m in MIGRATIONS:
            self.conn.executescript(m.read_text())
        self.db = SqliteDatabase(self.conn)

    def tearDown(self):
        self.conn.close()

    def gateway(self, transport, *, policies=None, controls=None, live=True, secrets=None):
        return ProviderGateway(ProviderRegistry(policies) if policies else ProviderRegistry(),
                               live_adapters=make_live_adapters(transport), live_allowed=live,
                               secrets=secrets if secrets is not None else {"TINYFISH_API_KEY": SECRET, "TAVILY_API_KEY": SECRET},
                               quota=D1Quota(self.db), controls=controls or {},
                               audit_sink=audit_sink(self.db, workspace_id=None, correlation_id="cor_test"),
                               sleep=lambda _: _noop())

    def rows(self, sql, *p):
        return [tuple(r) for r in self.conn.execute(sql, p).fetchall()]


async def _noop():
    return None


TF_OK = (200, {"results": [{"title": "T", "url": "https://shopee.co.id/x", "snippet": "S"}]})


class QuotaAndAuditTests(D1Case):
    async def test_live_call_is_audited_in_d1_without_secret(self):
        gw = self.gateway(FakeTransport(TF_OK))
        r = await gw.execute(SEARCH)
        self.assertEqual((r.provider_id, r.mode), ("tinyfish_search", ProviderMode.LIVE))
        rows = self.rows("SELECT provider_id, mode, outcome, attempts, correlation_id FROM provider_calls")
        self.assertEqual(rows, [("tinyfish_search", "live", "ok", 1, "cor_test")])
        dump = json.dumps(self.rows("SELECT * FROM provider_calls"))
        self.assertNotIn(SECRET, dump)
        self.assertEqual(self.rows("SELECT provider_id, requests FROM provider_usage_daily"), [("tinyfish_search", 1)])

    async def test_audit_persists_across_separate_gateways(self):
        await self.gateway(FakeTransport(TF_OK)).execute(SEARCH)
        await self.gateway(FakeTransport(TF_OK)).execute(SEARCH)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM provider_calls")[0][0], 2)
        self.assertEqual(self.rows("SELECT requests FROM provider_usage_daily")[0][0], 2)

    async def test_daily_quota_is_persistent_and_enforced(self):
        policies = (ProviderPolicy("tinyfish_search", Capability.WEB_SEARCH, True, ProviderMode.LIVE, daily_request_limit=2),)
        t = FakeTransport(TF_OK, TF_OK, TF_OK)
        for _ in range(2):
            await self.gateway(t, policies=policies).execute(SEARCH)
        with self.assertRaises(ProviderError) as ctx:
            await self.gateway(t, policies=policies).execute(SEARCH)
        self.assertEqual(ctx.exception.code, "quota_exceeded")
        self.assertEqual(len(t.calls), 2)

    async def test_monthly_quota_is_enforced(self):
        policies = (ProviderPolicy("tavily", Capability.WEB_SEARCH, True, ProviderMode.LIVE, daily_request_limit=50,
                                   monthly_request_limit=1),)
        t = FakeTransport((200, {"results": []}), (200, {"results": []}))
        await self.gateway(t, policies=policies).execute(SEARCH)
        with self.assertRaises(ProviderError) as ctx:
            await self.gateway(t, policies=policies).execute(SEARCH)
        self.assertEqual(ctx.exception.code, "quota_exceeded")

    async def test_owner_controls_disable_and_lower_limit(self):
        self.conn.execute("INSERT INTO provider_controls (provider_id, enabled, daily_limit) VALUES ('tinyfish_search', 0, NULL)")
        self.conn.execute("INSERT INTO provider_controls (provider_id, enabled, daily_limit) VALUES ('tavily', 1, 0)")
        self.conn.commit()
        controls = await load_controls(self.db)
        t = FakeTransport((200, {"results": []}))
        gw = self.gateway(t, controls=controls)
        with self.assertRaises(ProviderError) as ctx:  # tinyfish disabled -> tavily tried -> limit 0
            await gw.execute(SEARCH)
        self.assertEqual(ctx.exception.code, "quota_not_configured")
        self.assertEqual(t.calls, [])
        owner_limit = ProviderPolicy("tavily", Capability.WEB_SEARCH, True, ProviderMode.LIVE, daily_request_limit=5)
        self.assertEqual(ProviderGateway(ProviderRegistry((owner_limit,)), controls={"tavily": {"daily_limit": 999}})
                         .daily_limit(owner_limit), 5)  # owner can only lower

    async def test_failover_to_next_live_provider_then_fail_without_mock(self):
        t = FakeTransport((500, "x"), (500, "x"), (200, {"results": [{"title": "B", "url": "https://b.id"}]}))
        r = await self.gateway(t).execute(SEARCH)  # tinyfish 2 attempts (retry 1) -> tavily ok
        self.assertEqual(r.provider_id, "tavily")
        t2 = FakeTransport(*[(500, "x")] * 4)
        with self.assertRaises(ProviderError) as ctx:
            await self.gateway(t2).execute(SEARCH)
        self.assertEqual(ctx.exception.code, "upstream")  # never mock data once a live provider was eligible
        self.assertEqual(self.rows("SELECT COUNT(*) FROM provider_calls WHERE mode = 'mock'")[0][0], 0)

    async def test_missing_secret_falls_back_to_mock_and_is_audited(self):
        t = FakeTransport()
        r = await self.gateway(t, secrets={}).execute(SEARCH)
        self.assertEqual(r.mode, ProviderMode.MOCK)
        self.assertEqual(t.calls, [])
        denied = self.rows("SELECT live_denied FROM provider_calls")[0][0]
        self.assertIn("secret_missing", denied)

    async def test_pinned_provider_has_no_fallback(self):
        with self.assertRaises(ProviderError) as ctx:
            await self.gateway(FakeTransport(), secrets={}).execute(SEARCH, provider_id="tavily")
        self.assertEqual(ctx.exception.code, "live_unavailable")

    def test_search_hypotheses_keeps_provenance(self):
        from zovrena.providers.contracts import ProviderResult
        res = ProviderResult("tavily", Capability.WEB_SEARCH, ({"title": "T", "snippet": "S", "url": "https://a.id"},), 1,
                             ProviderMode.LIVE)
        out = search_hypotheses(res)
        self.assertEqual((out["hypotheses"], out["sources"], out["mode"]), (["T — S"], ["https://a.id"], "live"))


if __name__ == "__main__":
    unittest.main()
