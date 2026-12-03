"""Provider gateway: the only path from workflows to provider adapters.

Live execution requires ALL of the following, otherwise the deterministic mock is used
(and the denial reason is audited):

1. a registry policy for the capability with ``enabled=True`` and ``mode=LIVE``;
2. the global live flag (``live_allowed``) — the Worker passes ``False``; there is no env
   switch in this milestone, enabling it is an owner-approved code change;
3. the kill switch is off;
4. a live adapter implementation is registered for that provider (none ship today);
5. the adapter's secret is present (passed only to the adapter, never logged).

Then, per attempt: quota counter (required, ``daily_request_limit`` > 0), timeout
(``asyncio.wait_for``), bounded retries with backoff for retryable errors, result
validation and error normalization to ``ProviderError``. Every call appends an audit
record (no secrets, no raw provider bodies).
"""
from __future__ import annotations

import asyncio
import time
from typing import Awaitable, Callable, Iterable, Mapping

from .contracts import Capability, ProviderError, ProviderMode, ProviderRequest, ProviderResult
from .mock import DEFAULT_MOCKS
from .registry import ProviderRegistry

RequestCounter = Callable[[str], Awaitable[int]]  # increments and returns today's count for a provider


class ProviderGateway:
    timeout_scale = 1.0  # tests only

    def __init__(self, registry: ProviderRegistry, *, live_adapters: Iterable = (), mock_adapters: Iterable = DEFAULT_MOCKS,
                 live_allowed: bool = False, kill_switch: bool = False, secrets: Mapping[str, str] | None = None,
                 request_counter: RequestCounter | None = None, sleep: Callable[[float], Awaitable[None]] = asyncio.sleep):
        self.registry = registry
        self._live = {}
        for adapter in live_adapters:
            if getattr(adapter, "mode", None) is not ProviderMode.LIVE:
                raise ValueError(f"live adapter must declare mode=live: {adapter.provider_id}")
            self._live[adapter.provider_id] = adapter
        self._mocks = {a.capability: a for a in mock_adapters}
        self.live_allowed, self.kill_switch = bool(live_allowed), bool(kill_switch)
        self._secrets = dict(secrets or {})
        self._counter, self._sleep = request_counter, sleep
        self.audit: list[dict] = []

    def live_adapter_ids(self) -> tuple[str, ...]:
        return tuple(sorted(self._live))

    def _live_denials(self, policy) -> list[str]:
        reasons = []
        if not self.live_allowed:
            reasons.append("global_live_flag_off")
        if self.kill_switch:
            reasons.append("kill_switch_on")
        adapter = self._live.get(policy.provider_id)
        if adapter is None:
            reasons.append("adapter_not_implemented")
        elif adapter.capability is not policy.capability:
            reasons.append("adapter_capability_mismatch")
        elif adapter.secret_name and not self._secrets.get(adapter.secret_name):
            reasons.append("secret_missing")
        return reasons

    def _record(self, **entry) -> None:
        self.audit.append({"ts": round(time.time(), 3), **entry})

    async def execute(self, request: ProviderRequest) -> ProviderResult:
        denied = []
        for policy in self.registry.policies():
            if policy.capability is not request.capability or not policy.enabled or policy.mode is not ProviderMode.LIVE:
                continue
            reasons = self._live_denials(policy)
            if not reasons:
                return await self._execute_live(policy, request)
            denied.append(f"{policy.provider_id}:{'+'.join(reasons)}")
        mock = self._mocks.get(request.capability)
        if mock is None:
            self._record(capability=request.capability.value, mode="none", ok=False,
                         error_code="capability_unavailable", live_denied=", ".join(denied))
            raise ProviderError("capability_unavailable", detail=request.capability.value)
        result = await mock.execute(request)
        self._record(provider_id=mock.provider_id, capability=request.capability.value, mode="mock", ok=True,
                     attempts=1, live_denied=", ".join(denied) or "no_live_policy")
        return result

    async def _execute_live(self, policy, request: ProviderRequest) -> ProviderResult:
        adapter = self._live[policy.provider_id]
        started, attempts = time.time(), 0

        def fail(error: ProviderError):
            self._record(provider_id=policy.provider_id, capability=policy.capability.value, mode="live", ok=False,
                         attempts=attempts, error_code=error.code, ms=round((time.time() - started) * 1000))
            return error

        if policy.daily_request_limit <= 0 or self._counter is None:
            raise fail(ProviderError("quota_not_configured"))
        secret = self._secrets.get(adapter.secret_name) if adapter.secret_name else None
        while True:
            attempts += 1
            if await self._counter(policy.provider_id) > policy.daily_request_limit:
                raise fail(ProviderError("quota_exceeded"))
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
                    raise fail(ProviderError("invalid_response"))
                self._record(provider_id=policy.provider_id, capability=policy.capability.value, mode="live", ok=True,
                             attempts=attempts, ms=round((time.time() - started) * 1000))
                return result
            if not error.retryable or attempts > policy.max_retries:
                raise fail(error)
            await self._sleep(min(0.25 * 2 ** (attempts - 1), 2.0))


def search_hypotheses(result: ProviderResult) -> dict:
    """Map a search result to the workflow tool shape (untrusted -> hypotheses only)."""
    if result.capability is not Capability.WEB_SEARCH:
        raise ProviderError("invalid_response")
    statements = []
    for item in result.items:
        text = item.get("statement") or item.get("title") or ""
        if isinstance(text, str) and text.strip():
            statements.append(text.strip()[:500])
    return {"provider_id": result.provider_id, "mode": result.mode.value, "hypotheses": statements[:10]}
