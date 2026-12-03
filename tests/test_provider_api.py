"""Provider API (states, owner controls/test, research search/extract, internal verify) and idempotency mismatch."""
import json

from test_api_authz import ADMIN, ANALYST, OPERATOR, OWNER
from test_commerce_api import CommerceCase
from test_live_providers import SECRET, FakeTransport
from zovrena.http.app import App
from zovrena.security.clerk import JwksCache

TF_OK = (200, {"results": [{"title": "Tumbler", "url": "https://shopee.co.id/x", "snippet": "S"}]})
VERIFY_TOKEN = "v" * 40


class ProviderApiCase(CommerceCase):
    def live_app(self, transport, **env_over):
        env = {**self.app.env, "PROVIDERS_LIVE_ENABLED": "true", "TINYFISH_API_KEY": SECRET, "TAVILY_API_KEY": SECRET,
               "FIRECRAWL_API_KEY": SECRET, "OPS_VERIFY_TOKEN": VERIFY_TOKEN, **env_over}
        app = App(db=self.db, env={k: v for k, v in env.items() if v is not None},
                  jwks_cache_factory=lambda url: JwksCache(url, self.fetcher))
        app.provider_transport = transport
        return app

    def rows(self, sql, *p):
        return [tuple(r) for r in self.conn.execute(sql, p).fetchall()]


class ProviderStateTests(ProviderApiCase):
    async def test_states_without_flag_or_secrets(self):
        items = {i["provider_id"]: i for i in await self.ok("GET", f"{self.w}/providers", ANALYST)}
        self.assertEqual(items["tinyfish_search"]["state"], "PENDING_CREDENTIAL")
        self.assertEqual(items["tinyfish_agent"]["state"], "NOT_IMPLEMENTED")
        self.assertFalse(any(i["mode"] == "live" for i in items.values()))
        self.assertNotIn(SECRET, json.dumps(items))

    async def test_states_with_secret_but_global_flag_off(self):
        app = self.live_app(FakeTransport(), PROVIDERS_LIVE_ENABLED=None)
        items = {i["provider_id"]: i for i in await self.ok("GET", f"{self.w}/providers", ANALYST, app=app)}
        self.assertEqual(items["tinyfish_search"]["state"], "IMPLEMENTED")
        self.assertTrue(items["tinyfish_search"]["secret_configured"])
        self.assertEqual(items["serpapi"]["state"], "PENDING_CREDENTIAL")

    async def test_connected_then_live_after_successful_call_and_secret_never_returned(self):
        app = self.live_app(FakeTransport(TF_OK))
        items = {i["provider_id"]: i for i in await self.ok("GET", f"{self.w}/providers", ANALYST, app=app)}
        self.assertEqual(items["tinyfish_search"]["state"], "CONNECTED")
        res = await self.ok("POST", f"{self.w}/providers/tinyfish_search/test", OWNER, {}, app=app)
        self.assertEqual((res["mode"], res["result_count"]), ("live", 1))
        items = {i["provider_id"]: i for i in await self.ok("GET", f"{self.w}/providers", ANALYST, app=app)}
        self.assertEqual(items["tinyfish_search"]["state"], "LIVE")
        self.assertEqual(items["tinyfish_search"]["usage_today"], 1)
        self.assertNotIn(SECRET, json.dumps(items))
        self.assertNotIn(SECRET, json.dumps(self.rows("SELECT * FROM provider_calls")))

    async def test_failed_live_call_marks_degraded(self):
        app = self.live_app(FakeTransport((401, "no")))
        s, b = await self.req("POST", f"{self.w}/providers/tavily/test", OWNER, {}, app=app)
        self.assertEqual((s, b["error"]["details"]["provider_code"]), (502, "auth"))
        items = {i["provider_id"]: i for i in await self.ok("GET", f"{self.w}/providers", ANALYST, app=app)}
        self.assertEqual((items["tavily"]["state"], items["tavily"]["last_error"]), ("DEGRADED", "auth"))

    async def test_owner_controls_rbac_and_kill_switch(self):
        app = self.live_app(FakeTransport(TF_OK))
        s, _ = await self.req("PATCH", f"{self.w}/providers/tinyfish_search", ADMIN, {"enabled": False}, app=app)
        self.assertEqual(s, 403)  # settings.write is owner-only
        s, _ = await self.req("POST", f"{self.w}/providers/tinyfish_search/test", OPERATOR, {}, app=app)
        self.assertEqual(s, 403)
        item = await self.ok("PATCH", f"{self.w}/providers/tinyfish_search", OWNER, {"enabled": False, "daily_limit": 10}, app=app)
        self.assertEqual((item["state"], item["daily_limit"]), ("DISABLED", 10))
        s, b = await self.req("POST", f"{self.w}/providers/tinyfish_search/test", OWNER, {}, app=app)
        self.assertEqual((s, b["error"]["details"]["provider_code"]), (502, "live_unavailable"))
        self.assertIn("provider.control_updated", [r[0] for r in self.rows("SELECT action FROM audit_events")])
        s, _ = await self.req("PATCH", f"{self.w}/providers/nope", OWNER, {"enabled": True}, app=app)
        self.assertEqual(s, 404)
        kill = self.live_app(FakeTransport(), PROVIDERS_KILL_SWITCH="1")
        items = {i["provider_id"]: i for i in await self.ok("GET", f"{self.w}/providers", ANALYST, app=kill)}
        self.assertEqual(items["tavily"]["state"], "DISABLED")


class ResearchEndpointTests(ProviderApiCase):
    async def test_research_search_live_and_rbac(self):
        app = self.live_app(FakeTransport(TF_OK))
        s, _ = await self.req("POST", f"{self.w}/research/search", ANALYST, {"query": "tumbler"}, app=app)
        self.assertEqual(s, 403)
        res = await self.ok("POST", f"{self.w}/research/search", OPERATOR, {"query": "tumbler stainless"}, app=app)
        self.assertEqual((res["provider_id"], res["mode"]), ("tinyfish_search", "live"))
        self.assertTrue(res["items"][0]["label"].startswith("HYPOTHESIS"))
        row = self.rows("SELECT workspace_id, purpose, outcome FROM provider_calls")
        self.assertEqual(row, [(self.ws, "research_search", "ok")])

    async def test_research_search_mock_is_labelled(self):
        res = await self.ok("POST", f"{self.w}/research/search", OPERATOR, {"query": "tumbler"})
        self.assertEqual(res["mode"], "mock")
        self.assertTrue(res["notice"])

    async def test_research_extract_validation_and_live(self):
        app = self.live_app(FakeTransport((200, {"results": [{"url": "https://example.com/p", "title": "P", "text": "isi"}]})))
        s, _ = await self.req("POST", f"{self.w}/research/extract", OPERATOR, {"url": "http://example.com"}, app=app)
        self.assertEqual(s, 422)
        res = await self.ok("POST", f"{self.w}/research/extract", OPERATOR, {"url": "https://example.com/p"}, app=app)
        self.assertEqual((res["provider_id"], res["items"][0]["title"]), ("tinyfish_fetch", "P"))

    async def test_agent_web_search_uses_live_provider_with_run_audit(self):
        app = self.live_app(FakeTransport(TF_OK))
        run = await self.ok("POST", f"{self.w}/agents/product_research/runs", OPERATOR,
                            {"input": {"title": "Tumbler", "target_price_minor": 9_000_000, "supplier_cost_minor": 3_000_000}},
                            201, app=app)
        self.assertEqual(run["output"]["hypotheses"][0]["source"], "tinyfish_search")
        self.assertEqual(run["output"]["hypotheses"][0]["mode"], "live")
        self.assertEqual(self.rows("SELECT run_id, purpose FROM provider_calls"), [(run["run_id"], "agent_web_search")])


class InternalVerifyTests(ProviderApiCase):
    async def test_internal_verify_requires_token(self):
        app = self.live_app(FakeTransport(TF_OK))
        path = "/api/v1/internal/providers/tinyfish_search/verify"
        s, _ = await self.req("POST", path, None, {}, app=app)
        self.assertEqual(s, 404)
        s, _ = await self.req("POST", path, None, {}, headers={"x-ops-token": "wrong"}, app=app)
        self.assertEqual(s, 404)
        res = await self.ok("POST", path, None, {}, headers={"x-ops-token": VERIFY_TOKEN}, app=app)
        self.assertEqual((res["outcome"], res["mode"]), ("ok", "live"))
        no_token = self.live_app(FakeTransport(TF_OK), OPS_VERIFY_TOKEN=None)
        s, _ = await self.req("POST", path, None, {}, headers={"x-ops-token": ""}, app=no_token)
        self.assertEqual(s, 404)


class IdempotencyMismatchTests(ProviderApiCase):
    async def test_agent_key_reused_for_different_request_is_409(self):
        h = {"idempotency-key": "same-key-0001"}
        await self.ok("POST", f"{self.w}/agents/performance_analysis/runs", OPERATOR, {"input": {}}, 201, headers=h)
        s, b = await self.req("POST", f"{self.w}/agents/order_exception_analysis/runs", OPERATOR, {"input": {}}, headers=h)
        self.assertEqual((s, b["error"]["code"]), (409, "idempotency.key_reused"))
        s, b = await self.req("POST", f"{self.w}/agents/performance_analysis/runs", OPERATOR, {"input": {"x": 1}}, headers=h)
        self.assertEqual(s, 409)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM agent_runs")[0][0], 1)

    async def test_checkout_key_reused_for_different_cart_is_409(self):
        p = await self.published_product(stock=10)
        await self.place_order(p["variant_id"], 1, key="checkout-key-xyz1")
        s, b = await self.req("POST", "/api/v1/store/checkout", "user_customer", self.checkout_body(p["variant_id"], 3),
                              headers={"idempotency-key": "checkout-key-xyz1"}, app=self.store)
        self.assertEqual((s, b["error"]["code"]), (409, "idempotency.key_reused"))
        replay = await self.ok("POST", "/api/v1/store/checkout", "user_customer", self.checkout_body(p["variant_id"], 1), 200,
                               headers={"idempotency-key": "checkout-key-xyz1"}, app=self.store)
        self.assertTrue(replay["replayed"])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM orders")[0][0], 1)

    async def test_payment_instructions_flow_to_storefront(self):
        await self.ok("PATCH", f"{self.w}/settings", OWNER, {"payment_instructions": "Transfer BCA 123 a.n. ZOVRENA"})
        info = await self.ok("GET", "/api/v1/store/info", app=self.store)
        self.assertEqual(info["payment_instructions"], "Transfer BCA 123 a.n. ZOVRENA")
        s, _ = await self.req("PATCH", f"{self.w}/settings", OWNER, {"payment_instructions": "x" * 1001})
        self.assertEqual(s, 422)
