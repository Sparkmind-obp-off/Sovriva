"""Provider gateway: default-deny, mock/live separation, timeout, retry, limits, kill switch, audit."""
import asyncio
import unittest

from zovrena.providers.contracts import (Capability, ProviderError, ProviderMode, ProviderPolicy, ProviderRequest,
                                         ProviderResult)
from zovrena.providers.gateway import ProviderGateway
from zovrena.providers.mock import MockExtractionAdapter, MockSearchAdapter
from zovrena.providers.registry import DEFAULT_POLICIES, ProviderRegistry


class FakeLive:
    """Stand-in for a future live adapter. Never performs network I/O."""
    provider_id = "tavily"
    capability = Capability.WEB_SEARCH
    mode = ProviderMode.LIVE
    secret_name = "TAVILY_API_KEY"

    def __init__(self, behaviour=None):
        self.calls, self.behaviour, self.seen_secret = 0, behaviour or [], None

    async def execute(self, request, *, secret=None):
        self.calls += 1
        self.seen_secret = secret
        action = self.behaviour.pop(0) if self.behaviour else "ok"
        if action == "slow":
            await asyncio.sleep(5)
        if isinstance(action, ProviderError):
            raise action
        if action == "crash":
            raise RuntimeError("socket reset; api_key=sk-secret")
        return ProviderResult(provider_id=self.provider_id, capability=self.capability,
                              items=({"title": "x", "url": "https://example.com"},), source_count=1,
                              mode=ProviderMode.LIVE)


def live_policy(**kw):
    base = dict(provider_id="tavily", capability=Capability.WEB_SEARCH, enabled=True, mode=ProviderMode.LIVE,
                timeout_seconds=1, max_retries=2, daily_request_limit=5)
    base.update(kw)
    return ProviderPolicy(**base)


async def no_sleep(_):
    return None


def gateway(policy=None, adapter=None, *, live_allowed=True, kill=False, secrets=None, used=0):
    registry = ProviderRegistry((policy or live_policy(),))
    counts = {"n": used}

    async def counter(provider_id):
        counts["n"] += 1
        return counts["n"]
    gw = ProviderGateway(registry, live_adapters=[adapter] if adapter else [], live_allowed=live_allowed,
                         kill_switch=kill, secrets=secrets if secrets is not None else {"TAVILY_API_KEY": "sk-secret"},
                         request_counter=counter, sleep=no_sleep)
    return gw, counts


REQ = ProviderRequest(capability=Capability.WEB_SEARCH, query="botol stainless")


class DefaultDenyTests(unittest.IsolatedAsyncioTestCase):
    async def test_default_registry_routes_everything_to_mock(self):
        gw = ProviderGateway(ProviderRegistry())
        result = await gw.execute(REQ)
        self.assertEqual((result.provider_id, result.mode), ("mock_search", ProviderMode.MOCK))
        self.assertTrue(all(i["label"].startswith("HYPOTHESIS") for i in result.items))
        self.assertEqual(gw.audit[-1]["mode"], "mock")

    async def test_mock_output_is_deterministic(self):
        a = await MockSearchAdapter().execute(REQ)
        b = await MockSearchAdapter().execute(REQ)
        self.assertEqual(a, b)

    async def test_live_requires_every_gate(self):
        cases = {
            "global_live_flag_off": dict(live_allowed=False),
            "kill_switch_on": dict(kill=True),
            "secret_missing": dict(secrets={}),
        }
        for name, kw in cases.items():
            with self.subTest(name):
                adapter = FakeLive()
                gw, _ = gateway(adapter=adapter, **kw)
                result = await gw.execute(REQ)
                self.assertEqual(result.mode, ProviderMode.MOCK)  # falls back to mock, never live
                self.assertEqual(adapter.calls, 0)
                self.assertIn(name.split("_")[0], gw.audit[-1]["live_denied"])

    async def test_policy_disabled_or_mock_mode_never_calls_live(self):
        for policy in (live_policy(enabled=False, mode=ProviderMode.MOCK), live_policy(mode=ProviderMode.MOCK)):
            with self.subTest(policy=policy):
                adapter = FakeLive()
                gw, _ = gateway(policy, adapter)
                self.assertEqual((await gw.execute(REQ)).mode, ProviderMode.MOCK)
                self.assertEqual(adapter.calls, 0)

    async def test_no_live_adapter_registered_means_mock(self):
        gw, _ = gateway(adapter=None)
        result = await gw.execute(REQ)
        self.assertEqual(result.mode, ProviderMode.MOCK)
        self.assertIn("adapter_not_implemented", gw.audit[-1]["live_denied"])

    async def test_shipped_registry_without_global_flag_never_goes_live(self):
        from zovrena.providers.adapters import make_live_adapters
        calls = []

        async def transport(*a):
            calls.append(a)
            return 200, "{}"
        gw = ProviderGateway(ProviderRegistry(), live_adapters=make_live_adapters(transport),
                             secrets={"TAVILY_API_KEY": "k", "TINYFISH_API_KEY": "k"}, request_counter=no_sleep)
        result = await gw.execute(REQ)
        self.assertEqual(result.mode, ProviderMode.MOCK)
        self.assertEqual(calls, [])
        self.assertIn("global_live_flag_off", gw.audit[-1]["live_denied"])
        paid = [p for p in DEFAULT_POLICIES if p.capability is Capability.BROWSER_AUTOMATION]
        self.assertTrue(paid and all(not p.enabled for p in paid))

    async def test_mock_adapter_cannot_claim_live(self):
        with self.assertRaises(ValueError):
            ProviderGateway(ProviderRegistry(), live_adapters=[MockSearchAdapter()])

    async def test_unsupported_capability_is_rejected(self):
        gw = ProviderGateway(ProviderRegistry())
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(ProviderRequest(capability=Capability.VIDEO_GENERATION, query="x"))
        self.assertEqual(ctx.exception.code, "capability_unavailable")


class LiveExecutionTests(unittest.IsolatedAsyncioTestCase):
    async def test_live_path_passes_secret_only_to_adapter_and_audits_without_it(self):
        adapter = FakeLive()
        gw, _ = gateway(adapter=adapter)
        result = await gw.execute(REQ)
        self.assertEqual(result.mode, ProviderMode.LIVE)
        self.assertEqual(adapter.seen_secret, "sk-secret")
        self.assertNotIn("sk-secret", repr(gw.audit))
        self.assertEqual(gw.audit[-1]["attempts"], 1)

    async def test_timeout_is_enforced_and_normalized(self):
        adapter = FakeLive(["slow", "slow", "slow"])
        gw, _ = gateway(live_policy(timeout_seconds=1, max_retries=0), adapter)
        gw.timeout_scale = 0.01  # keep the test fast: 1 s policy -> 10 ms
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(REQ)
        self.assertEqual(ctx.exception.code, "timeout")
        self.assertTrue(ctx.exception.retryable)

    async def test_retryable_errors_are_retried_up_to_policy(self):
        adapter = FakeLive([ProviderError("upstream", retryable=True), ProviderError("rate_limited", retryable=True), "ok"])
        gw, counts = gateway(adapter=adapter)
        result = await gw.execute(REQ)
        self.assertEqual(result.mode, ProviderMode.LIVE)
        self.assertEqual(adapter.calls, 3)
        self.assertEqual(counts["n"], 3)  # every attempt counts toward the quota
        self.assertEqual(gw.audit[-1]["attempts"], 3)

    async def test_non_retryable_errors_fail_fast(self):
        adapter = FakeLive([ProviderError("auth", retryable=False), "ok"])
        gw, _ = gateway(adapter=adapter)
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(REQ)
        self.assertEqual((ctx.exception.code, adapter.calls), ("auth", 1))

    async def test_unexpected_exceptions_are_normalized_without_leaking_detail(self):
        adapter = FakeLive(["crash"])
        gw, _ = gateway(live_policy(max_retries=0), adapter)
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(REQ)
        self.assertEqual(ctx.exception.code, "upstream")
        self.assertNotIn("sk-secret", str(ctx.exception) + repr(gw.audit))

    async def test_daily_limit_blocks_before_calling_adapter(self):
        adapter = FakeLive()
        gw, _ = gateway(live_policy(daily_request_limit=2), adapter, used=2)
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(REQ)
        self.assertEqual(ctx.exception.code, "quota_exceeded")
        self.assertEqual(adapter.calls, 0)

    async def test_live_without_limit_or_counter_is_refused(self):
        adapter = FakeLive()
        gw, _ = gateway(live_policy(daily_request_limit=0), adapter)
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(REQ)
        self.assertEqual(ctx.exception.code, "quota_not_configured")
        registry = ProviderRegistry((live_policy(),))
        gw2 = ProviderGateway(registry, live_adapters=[FakeLive()], live_allowed=True,
                              secrets={"TAVILY_API_KEY": "k"}, request_counter=None)
        with self.assertRaises(ProviderError) as ctx:
            await gw2.execute(REQ)
        self.assertEqual(ctx.exception.code, "quota_not_configured")

    async def test_malformed_live_result_is_rejected(self):
        class Bad(FakeLive):
            async def execute(self, request, *, secret=None):
                return {"not": "a ProviderResult"}
        gw, _ = gateway(adapter=Bad())
        with self.assertRaises(ProviderError) as ctx:
            await gw.execute(REQ)
        self.assertEqual(ctx.exception.code, "invalid_response")


class ExtractionMockTests(unittest.IsolatedAsyncioTestCase):
    async def test_extraction_mock_only_accepts_https_and_marks_untrusted(self):
        adapter = MockExtractionAdapter()
        ok = await adapter.execute(ProviderRequest(capability=Capability.WEB_EXTRACTION, query="https://example.com/p"))
        self.assertEqual(ok.items[0]["trust"], "untrusted_provider_output")
        with self.assertRaises(ProviderError):
            await adapter.execute(ProviderRequest(capability=Capability.WEB_EXTRACTION, query="file:///etc/passwd"))

    def test_request_validation(self):
        with self.assertRaises(ValueError):
            ProviderRequest(capability=Capability.WEB_SEARCH, query="")
        with self.assertRaises(ValueError):
            ProviderRequest(capability=Capability.WEB_SEARCH, query="x" * 2001)


if __name__ == "__main__":
    unittest.main()
