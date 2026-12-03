"""Provider gateway: the only path from workflows/API to provider adapters.

Live execution for a provider requires ALL of:
1. a registry policy with ``enabled=True`` and ``mode=LIVE`` for the capability;
2. the global live flag (``live_allowed``; Worker var ``PROVIDERS_LIVE_ENABLED``);
3. the global kill switch off and the provider not disabled in ``controls`` (D1 ``provider_controls``);
4. a registered live adapter implementation;
5. the adapter's secret present (passed only to the adapter, never logged).

Per live attempt: persistent quota (daily, optional monthly), timeout, bounded retry with
backoff for retryable errors, result validation and error normalization. Live providers for a
capability are tried in registry order; if every eligible live provider fails, the call FAILS
with the last provider's normalized error instead of silently returning mock data. Only when no live provider is
eligible is the deterministic mock used. Every call is audited (memory + optional async sink,
which the app persists to D1 ``provider_calls``); audits never contain secrets or raw bodies.
"""
from __future__ import annotations

import asyncio
import time
from typing import Awaitable, Callable, Iterable, Mapping

from .contracts import Capability, ProviderError, ProviderMode, ProviderRequest, ProviderResult
from .mock import DEFAULT_MOCKS
from .registry import ProviderRegistry

AuditSink = Callable[[dict], Awaitable[None]]


class ProviderGateway:
    timeout_scale = 1.0  # tests only

    def __init__(self, registry: ProviderRegistry, *, live_adapters: Iterable = (), mock_adapters: Iterable = DEFAULT_MOCKS,
                 live_allowed: bool = False, kill_switch: bool = False, secrets: Mapping[str, str] | None = None,
                 quota=None, request_counter=None, controls: Mapping[str, dict] | None = None,
                 audit_sink: AuditSink | None = None, sleep: Callable[[float], Awaitable[None]] = asyncio.sleep):
        self.registry = registry
        self._live = {}
        for adapter in live_adapters:
            if getattr(adapter, "mode", None) is not ProviderMode.LIVE:
                raise ValueError(f"live adapter must declare mode=live: {adapter.provider_id}")
            self._live[adapter.provider_id] = adapter
        self._mocks = {a.capability: a for a in mock_adapters}
        self.live_allowed, self.kill_switch = bool(live_allowed), bool(kill_switch)
        self._secrets = {k: v for k, v in dict(secrets or {}).items() if v}
        self._quota = quota if quota is not None else (_FunctionQuota(request_counter) if request_counter else None)
        self._controls = dict(controls or {})
        self._sink, self._sleep = audit_sink, sleep
        self.audit: list[dict] = []

    # ------------------------------------------------------------ introspection
    def live_adapter_ids(self) -> tuple[str, ...]:
        return tuple(sorted(self._live))

    def has_secret(self, provider_id: str) -> bool:
        adapter = self._live.get(provider_id)
        return bool(adapter and (not adapter.secret_name or self._secrets.get(adapter.secret_name)))

    def live_denials(self, policy) -> list[str]:
        reasons = []
        if not policy.enabled or policy.mode is not ProviderMode.LIVE:
            reasons.append("policy_disabled")
        if not self.live_allowed:
            reasons.append("global_live_flag_off")
        if self.kill_switch:
            reasons.append("kill_switch_on")
        control = self._controls.get(policy.provider_id) or {}
        if control.get("enabled") in (0, False):
            reasons.append("provider_disabled_by_owner")
        adapter = self._live.get(policy.provider_id)
        if adapter is None:
            reasons.append("adapter_not_implemented")
        elif adapter.capability is not policy.capability:
            reasons.append("adapter_capability_mismatch")
        elif adapter.secret_name and not self._secrets.get(adapter.secret_name):
            reasons.append("secret_missing")
        return reasons

    def daily_limit(self, policy) -> int:
        limit = policy.daily_request_limit
        override = (self._controls.get(policy.provider_id) or {}).get("daily_limit")
        if isinstance(override, int) and override >= 0:
            limit = min(limit, override)  # owner may only lower the code limit
        return limit

    async def _record(self, **entry) -> None:
        entry = {"ts": round(time.time(), 3), **entry}
        self.audit.append(entry)
        if self._sink is not None:
            try:
                await self._sink(entry)
            except Exception as exc:  # audit persistence must never break the caller
                print(f"provider_audit_persist_failed {type(exc).__name__}")

    # ----------------------------------------------------------------- execute
    async def execute(self, request: ProviderRequest, *, provider_id: str | None = None) -> ProviderResult:
        """Run a request. ``provider_id`` pins one provider (owner test); no fallback then."""
        denied, last_error, attempted = [], None, False
        for policy in self.registry.policies():
            if policy.capability is not request.capability:
                continue
            if provider_id and policy.provider_id != provider_id:
                continue
            if not policy.enabled and not provider_id:
                continue
            reasons = self.live_denials(policy)
            if reasons:
                denied.append(f"{policy.provider_id}:{'+'.join(reasons)}")
                continue
            attempted = True
            try:
                return await self._execute_live(policy, request)
            except ProviderError as exc:
                last_error = exc
                continue
        if provider_id:
            if not attempted:
                await self._record(provider_id=provider_id, capability=request.capability.value, mode="none",
                                   outcome="denied", attempts=0, error_code="live_unavailable", live_denied=", ".join(denied))
                raise ProviderError("live_unavailable", detail=", ".join(denied)[:200] or "unknown_provider")
            raise last_error
        if attempted:  # every eligible live provider failed: never silently fall back to mock data
            raise last_error
        mock = self._mocks.get(request.capability)
        if mock is None:
            await self._record(provider_id="none", capability=request.capability.value, mode="none", outcome="denied",
                               attempts=0, error_code="capability_unavailable", live_denied=", ".join(denied))
            raise ProviderError("capability_unavailable", detail=request.capability.value)
        result = await mock.execute(request)
        await self._record(provider_id=mock.provider_id, capability=request.capability.value, mode="mock", outcome="ok",
                           attempts=1, live_denied=", ".join(denied) or "no_live_policy")
        return result

    async def _execute_live(self, policy, request: ProviderRequest) -> ProviderResult:
        adapter = self._live[policy.provider_id]
        started, attempts = time.time(), 0
        limit = self.daily_limit(policy)

        async def fail(error: ProviderError):
            await self._record(provider_id=policy.provider_id, capability=policy.capability.value, mode="live",
                               outcome="error", attempts=attempts, error_code=error.code,
                               latency_ms=round((time.time() - started) * 1000))
            return error

        if limit <= 0 or self._quota is None:
            raise await fail(ProviderError("quota_not_configured"))
        if policy.monthly_request_limit and await self._quota.month_total(policy.provider_id) >= policy.monthly_request_limit:
            raise await fail(ProviderError("quota_exceeded", detail="monthly"))
        secret = self._secrets.get(adapter.secret_name) if adapter.secret_name else None
        while True:
            attempts += 1
            if await self._quota.incr(policy.provider_id) > limit:
                raise await fail(ProviderError("quota_exceeded", detail="daily"))
            try:
                result = await asyncio.wait_for(adapter.execute(request, secret=secret),
                                                timeout=policy.timeout_seconds * self.timeout_scale)
            except asyncio.TimeoutError:
                error = ProviderError("timeout", retryable=True)
            except ProviderError as exc:
                error = ProviderError(exc.code, retryable=exc.retryable)  # drop adapter detail text
            except Exception as exc:  # never propagate raw messages (may contain URLs/keys)
                error = ProviderError("upstream", retryable=True, detail=type(exc).__name__)
            else:
                if (not isinstance(result, ProviderResult) or result.provider_id != policy.provider_id
                        or result.capability is not policy.capability or result.mode is not ProviderMode.LIVE):
                    raise await fail(ProviderError("invalid_response"))
                await self._record(provider_id=policy.provider_id, capability=policy.capability.value, mode="live",
                                   outcome="ok", attempts=attempts, latency_ms=round((time.time() - started) * 1000),
                                   result_count=len(result.items))
                return result
            if not error.retryable or attempts > policy.max_retries:
                raise await fail(error)
            await self._sleep(min(0.25 * 2 ** (attempts - 1), 2.0))


class _FunctionQuota:
    """Adapter for a simple ``async counter(provider_id) -> int`` (tests)."""

    def __init__(self, counter):
        self._counter = counter

    async def incr(self, provider_id: str) -> int:
        return await self._counter(provider_id)

    async def month_total(self, provider_id: str) -> int:
        return 0


def search_hypotheses(result: ProviderResult) -> dict:
    """Map a search result to the workflow tool shape (untrusted -> hypotheses only, provenance kept)."""
    if result.capability is not Capability.WEB_SEARCH:
        raise ProviderError("invalid_response")
    statements, sources = [], []
    for item in result.items:
        text = item.get("statement") or item.get("title") or ""
        if not isinstance(text, str) or not text.strip():
            continue
        snippet = item.get("snippet")
        line = text.strip()[:300] + (f" — {snippet.strip()[:300]}" if isinstance(snippet, str) and snippet.strip() else "")
        statements.append(line)
        sources.append(item.get("url"))
    return {"provider_id": result.provider_id, "mode": result.mode.value, "hypotheses": statements[:10],
            "sources": sources[:10]}
