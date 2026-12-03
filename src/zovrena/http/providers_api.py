"""Provider operations API: status, owner controls, owner test, audit, research search/extract,
and an internal token-protected verification endpoint for production checks."""
from __future__ import annotations

import hmac
import re

from ..providers.adapters import ADAPTER_CLASSES, make_live_adapters
from ..providers.contracts import Capability, ProviderError, ProviderMode, ProviderRequest
from ..providers.gateway import ProviderGateway
from ..providers.http import default_transport
from ..providers.registry import PROVIDER_INFO, ProviderRegistry
from ..providers.store import D1Quota, audit_sink, load_controls
from .base import ApiError, HttpResponse, now_iso

SECRET_NAMES = ("TAVILY_API_KEY", "SERPAPI_API_KEY", "TINYFISH_API_KEY", "FIRECRAWL_API_KEY")
PROVIDER_RE = re.compile(r"^[a-z_]{1,40}$")
VERIFY_REQUESTS = {
    Capability.WEB_SEARCH: "toko online perlengkapan rumah tangga Indonesia",
    Capability.WEB_EXTRACTION: "https://example.com/",
}


def _flag(value) -> bool:
    return str(value or "").strip().lower() in ("1", "true", "yes", "on")


class ProvidersMixin:
    provider_transport = None  # tests inject a fake transport; Worker uses js.fetch

    def providers_live_allowed(self) -> bool:
        return _flag(self.env.get("PROVIDERS_LIVE_ENABLED"))

    def providers_kill_switch(self) -> bool:
        return _flag(self.env.get("PROVIDERS_KILL_SWITCH"))

    async def provider_gateway(self, *, workspace_id=None, correlation_id=None, run_id=None, purpose=None) -> ProviderGateway:
        secrets = {k: str(self.env.get(k) or "").strip() for k in SECRET_NAMES}
        transport = self.provider_transport or default_transport()
        return ProviderGateway(
            ProviderRegistry(), live_adapters=make_live_adapters(transport), live_allowed=self.providers_live_allowed(),
            kill_switch=self.providers_kill_switch(), secrets=secrets, quota=D1Quota(self.db),
            controls=await load_controls(self.db),
            audit_sink=audit_sink(self.db, workspace_id=workspace_id, correlation_id=correlation_id, run_id=run_id,
                                  purpose=purpose))

    # ------------------------------------------------------------------ state
    async def provider_states(self, gw: ProviderGateway) -> list[dict]:
        last, usage = {}, {}
        try:
            for r in await self.db.all(
                    "SELECT provider_id, outcome, error_code, MAX(created_at) AS at FROM provider_calls "
                    "WHERE mode = 'live' GROUP BY provider_id"):
                last[r["provider_id"]] = r
            usage = await D1Quota(self.db).usage()
        except Exception as exc:  # pre-0004 schema
            print(f"provider_state_unavailable {type(exc).__name__}")
        items = []
        for policy in gw.registry.policies():
            pid = policy.provider_id
            reasons = gw.live_denials(policy)
            info = PROVIDER_INFO.get(pid, {})
            if pid not in ADAPTER_CLASSES:
                state = "NOT_IMPLEMENTED"
            elif any(r in reasons for r in ("policy_disabled", "kill_switch_on", "provider_disabled_by_owner")):
                state = "DISABLED"
            elif "secret_missing" in reasons:
                state = "PENDING_CREDENTIAL"
            elif "global_live_flag_off" in reasons:
                state = "IMPLEMENTED"
            elif pid in last:
                state = "LIVE" if last[pid]["outcome"] == "ok" else "DEGRADED"
            else:
                state = "CONNECTED"
            live_ready = not reasons
            items.append({
                "provider_id": pid, "name": info.get("name", pid), "capability": policy.capability.value,
                "state": state, "enabled": live_ready, "mode": "live" if live_ready else "mock",
                "secret_name": info.get("secret"), "secret_configured": gw.has_secret(pid) if pid in ADAPTER_CLASSES else False,
                "daily_limit": gw.daily_limit(policy), "monthly_limit": policy.monthly_request_limit or None,
                "usage_today": usage.get(pid, {}).get("today", 0), "usage_month": usage.get(pid, {}).get("month", 0),
                "last_live_call": last.get(pid, {}).get("at"), "last_error": (last.get(pid) or {}).get("error_code"),
                "denied_reasons": reasons, "cost_policy": info.get("cost", ""), "docs": info.get("docs"),
                "health": state.lower()})
        return items

    async def ops_providers(self, ctx, m):
        gw = await self.provider_gateway(workspace_id=m.workspace_id, correlation_id=ctx.correlation_id)
        items = await self.provider_states(gw)
        items += [
            {"provider_id": "mock_search", "name": "Mock search (fallback)", "capability": "web_search", "state": "IMPLEMENTED",
             "enabled": True, "mode": "mock", "health": "healthy", "reason": "Dipakai bila tidak ada penyedia live yang siap",
             "cost_policy": "Rp0"},
            {"provider_id": "template_llm", "name": "Template teks", "capability": "text_generation", "state": "IMPLEMENTED",
             "enabled": True, "mode": "mock", "health": "healthy",
             "reason": "Template deterministik (zovrena.agents.text), tanpa panggilan model", "cost_policy": "Rp0"},
            {"provider_id": "manual_payment", "name": "Pembayaran manual", "capability": "payments", "state": "IMPLEMENTED",
             "enabled": True, "mode": "manual", "health": "healthy",
             "reason": "Belum ada payment gateway; pembayaran dikonfirmasi manual oleh owner/admin", "cost_policy": "Rp0"},
            {"provider_id": "manual_shipping", "name": "Pengiriman manual", "capability": "shipping", "state": "IMPLEMENTED",
             "enabled": True, "mode": "manual", "health": "healthy", "reason": "Resi diisi manual; belum ada integrasi kurir",
             "cost_policy": "Rp0"},
            {"provider_id": "manual_marketplace", "name": "Marketplace manual", "capability": "marketplace", "state": "IMPLEMENTED",
             "enabled": True, "mode": "manual", "health": "healthy", "reason": "Listing marketplace dikelola manual",
             "cost_policy": "Rp0"},
        ]
        return self._ok(items, live_flag=self.providers_live_allowed(), kill_switch=self.providers_kill_switch())

    async def ops_provider_patch(self, ctx, m, sub):
        pid = sub
        if not PROVIDER_RE.match(pid) or ProviderRegistry().get(pid) is None:
            raise ApiError(404, "resource.not_found", "Penyedia tidak ditemukan.")
        body = self.json_body(ctx)
        enabled, limit = body.get("enabled"), body.get("daily_limit")
        errors = []
        if enabled is not None and not isinstance(enabled, bool):
            errors.append({"field": "enabled", "code": "boolean_required"})
        if limit is not None and (isinstance(limit, bool) or not isinstance(limit, int) or not 0 <= limit <= 100000):
            errors.append({"field": "daily_limit", "code": "integer_0_100000"})
        if errors or (enabled is None and "daily_limit" not in body):
            raise self.invalid(errors or [{"field": "*", "code": "no_changes"}])
        current = (await load_controls(self.db)).get(pid, {"enabled": 1, "daily_limit": None})
        new_enabled = int(enabled) if enabled is not None else current["enabled"]
        new_limit = limit if "daily_limit" in body else current["daily_limit"]
        await self.db.batch([
            ("INSERT INTO provider_controls (provider_id, enabled, daily_limit, updated_by, updated_at) VALUES (?, ?, ?, ?, ?) "
             "ON CONFLICT (provider_id) DO UPDATE SET enabled = excluded.enabled, daily_limit = excluded.daily_limit, "
             "updated_by = excluded.updated_by, updated_at = excluded.updated_at",
             [pid, new_enabled, new_limit, self._actor(ctx), now_iso()]),
            self.audit_statement(ctx, m.workspace_id, "provider.control_updated", "provider", pid,
                                 {"enabled": bool(new_enabled), "daily_limit": new_limit})])
        gw = await self.provider_gateway(workspace_id=m.workspace_id, correlation_id=ctx.correlation_id)
        return self._ok(next(i for i in await self.provider_states(gw) if i["provider_id"] == pid))

    async def _run_provider(self, gw, capability, query, provider_id=None, max_results=5):
        try:
            request = ProviderRequest(capability=capability, query=query, max_results=max_results)
        except ValueError as exc:
            raise self.invalid([{"field": "query", "code": str(exc)}])
        try:
            return await gw.execute(request, provider_id=provider_id)
        except ProviderError as exc:
            raise ApiError(502, "provider.unavailable", "Penyedia tidak dapat memproses permintaan.",
                           {"provider_code": exc.code})

    @staticmethod
    def _result_payload(result, gw) -> dict:
        last = gw.audit[-1] if gw.audit else {}
        return {"provider_id": result.provider_id, "capability": result.capability.value, "mode": result.mode.value,
                "items": list(result.items), "result_count": len(result.items), "latency_ms": last.get("latency_ms"),
                "attempts": last.get("attempts"),
                "notice": None if result.mode is ProviderMode.LIVE else "Data contoh (mock): tidak ada penyedia live yang siap."}

    async def ops_provider_test(self, ctx, m, sub):
        pid = sub
        policy = ProviderRegistry().get(pid) if PROVIDER_RE.match(pid) else None
        if policy is None:
            raise ApiError(404, "resource.not_found", "Penyedia tidak ditemukan.")
        if policy.capability not in VERIFY_REQUESTS:
            raise ApiError(409, "provider.not_testable", "Kapabilitas penyedia ini belum dapat diuji.")
        gw = await self.provider_gateway(workspace_id=m.workspace_id, correlation_id=ctx.correlation_id, purpose="owner_test")
        result = await self._run_provider(gw, policy.capability, VERIFY_REQUESTS[policy.capability], pid, 3)
        return self._ok(self._result_payload(result, gw))

    async def ops_provider_calls(self, ctx, m):
        rows = await self.db.all(
            "SELECT id, provider_id, capability, mode, outcome, attempts, latency_ms, error_code, live_denied, purpose, "
            "correlation_id, run_id, created_at FROM provider_calls WHERE workspace_id = ? OR workspace_id IS NULL "
            "ORDER BY created_at DESC LIMIT 200", (m.workspace_id,))
        return self._ok(rows)

    async def ops_research_search(self, ctx, m):
        body = self.json_body(ctx)
        query = body.get("query")
        pid = body.get("provider_id")
        if pid is not None and (not isinstance(pid, str) or not PROVIDER_RE.match(pid)):
            raise self.invalid([{"field": "provider_id", "code": "invalid"}])
        n = body.get("max_results", 8)
        if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= 10:
            raise self.invalid([{"field": "max_results", "code": "integer_1_10"}])
        if not isinstance(query, str) or not 2 <= len(query.strip()) <= 300:
            raise self.invalid([{"field": "query", "code": "text_2_300"}])
        gw = await self.provider_gateway(workspace_id=m.workspace_id, correlation_id=ctx.correlation_id, purpose="research_search")
        result = await self._run_provider(gw, Capability.WEB_SEARCH, query.strip(), pid, n)
        return self._ok(self._result_payload(result, gw))

    async def ops_research_extract(self, ctx, m):
        body = self.json_body(ctx)
        url, pid = body.get("url"), body.get("provider_id")
        if pid is not None and (not isinstance(pid, str) or not PROVIDER_RE.match(pid)):
            raise self.invalid([{"field": "provider_id", "code": "invalid"}])
        if not isinstance(url, str) or not url.startswith("https://") or len(url) > 2000:
            raise self.invalid([{"field": "url", "code": "https_url_required"}])
        gw = await self.provider_gateway(workspace_id=m.workspace_id, correlation_id=ctx.correlation_id, purpose="research_extract")
        result = await self._run_provider(gw, Capability.WEB_EXTRACTION, url.strip(), pid, 1)
        return self._ok(self._result_payload(result, gw))

    # ---------------------------------------------------- internal verification
    async def internal_provider_verify(self, ctx, pid) -> HttpResponse:
        """Token-protected (OPS_VERIFY_TOKEN secret) production check. 404 when the token is not configured."""
        expected = str(self.env.get("OPS_VERIFY_TOKEN") or "")
        supplied = ctx.request.headers.get("x-ops-token", "")
        if len(expected) < 32 or not hmac.compare_digest(expected.encode(), supplied.encode()):
            raise ApiError(404, "resource.not_found", "Resource tidak ditemukan.")
        policy = ProviderRegistry().get(pid) if PROVIDER_RE.match(pid) else None
        if policy is None or policy.capability not in VERIFY_REQUESTS:
            raise ApiError(404, "resource.not_found", "Penyedia tidak ditemukan.")
        gw = await self.provider_gateway(correlation_id=ctx.correlation_id, purpose="ops_verify")
        try:
            result = await gw.execute(ProviderRequest(capability=policy.capability, query=VERIFY_REQUESTS[policy.capability],
                                                      max_results=3), provider_id=pid)
        except ProviderError as exc:
            return HttpResponse(200, {"data": {"provider_id": pid, "outcome": "error", "provider_code": exc.code,
                                               "attempts": (gw.audit[-1] if gw.audit else {}).get("attempts")}})
        payload = self._result_payload(result, gw)
        payload["items"] = [{"title": i.get("title"), "url": i.get("url") or i.get("final_url")} for i in payload["items"]]
        return HttpResponse(200, {"data": {**payload, "outcome": "ok"}})
