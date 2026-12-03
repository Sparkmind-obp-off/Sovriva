"""Default-deny provider registry; only mock adapters are active in the first slice."""
from __future__ import annotations

from dataclasses import dataclass

from .contracts import Capability, ProviderMode, ProviderPolicy


@dataclass(frozen=True, slots=True)
class ProviderStatus:
    provider_id: str
    capability: Capability
    enabled: bool
    mode: ProviderMode
    reason: str


DEFAULT_POLICIES: tuple[ProviderPolicy, ...] = (
    ProviderPolicy("tavily", Capability.WEB_SEARCH),
    ProviderPolicy("serpapi", Capability.WEB_SEARCH),
    ProviderPolicy("firecrawl", Capability.WEB_EXTRACTION),
    ProviderPolicy("tinyfish", Capability.BROWSER_AUTOMATION),
)


class ProviderRegistry:
    def __init__(self, policies: tuple[ProviderPolicy, ...] = DEFAULT_POLICIES) -> None:
        self._policies = {policy.provider_id: policy for policy in policies}

    def policies(self) -> tuple[ProviderPolicy, ...]:
        return tuple(self._policies.values())

    def status(self) -> tuple[ProviderStatus, ...]:
        return tuple(
            ProviderStatus(
                provider_id=policy.provider_id,
                capability=policy.capability,
                enabled=policy.enabled,
                mode=policy.mode,
                reason="disabled_by_default" if not policy.enabled else "owner_policy_enabled",
            )
            for policy in self._policies.values()
        )

    def require_live_enabled(self, provider_id: str) -> ProviderPolicy:
        policy = self._policies.get(provider_id)
        if policy is None:
            raise KeyError(f"unknown provider: {provider_id}")
        if not policy.enabled or policy.mode is not ProviderMode.LIVE:
            raise PermissionError(f"provider {provider_id} is not enabled for live use")
        raise RuntimeError("live adapters are not implemented in the initial mock-only milestone")
