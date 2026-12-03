"""Provider registry: one policy per provider. Live use additionally needs the global live flag,
the secret and an implemented adapter (see gateway). Order = preference within a capability.

Limits are deliberately set BELOW each provider's verified free allowance (2026-12-03) so that
normal operation stays Rp0:
- TinyFish Search: free 12,000 requests/day (Hobby)          -> 300/day
- TinyFish Fetch:  free 1,000 URLs/day                        -> 100/day
- Tavily:          free 1,000 credits/month (basic search = 1) -> 25/day, 800/month
- Firecrawl:       free plan credits (1 credit / scrape)       -> 20/day, 300/month
- SerpApi:         free plan ~250 searches/month (unverified, no key supplied) -> 5/day, 200/month
"""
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


L = ProviderMode.LIVE
DEFAULT_POLICIES: tuple[ProviderPolicy, ...] = (
    ProviderPolicy("tinyfish_search", Capability.WEB_SEARCH, True, L, timeout_seconds=15, max_retries=1, daily_request_limit=300),
    ProviderPolicy("tavily", Capability.WEB_SEARCH, True, L, timeout_seconds=15, max_retries=1, daily_request_limit=25,
                   monthly_request_limit=800),
    ProviderPolicy("serpapi", Capability.WEB_SEARCH, True, L, timeout_seconds=15, max_retries=0, daily_request_limit=5,
                   monthly_request_limit=200),
    ProviderPolicy("tinyfish_fetch", Capability.WEB_EXTRACTION, True, L, timeout_seconds=25, max_retries=0, daily_request_limit=100),
    ProviderPolicy("firecrawl", Capability.WEB_EXTRACTION, True, L, timeout_seconds=25, max_retries=0, daily_request_limit=20,
                   monthly_request_limit=300),
    # TinyFish Agent / Browser (browser automation) draw from a paid wallet: registered, never enabled.
    ProviderPolicy("tinyfish_agent", Capability.BROWSER_AUTOMATION),
)

# Static facts shown to the owner (verified from official docs on 2026-12-03).
PROVIDER_INFO = {
    "tinyfish_search": {"name": "TinyFish TinySearch", "secret": "TINYFISH_API_KEY", "cost": "Gratis s/d 12.000 req/hari (Hobby)",
                        "docs": "https://docs.tinyfish.ai/tinysearch/reference"},
    "tavily": {"name": "Tavily Search", "secret": "TAVILY_API_KEY", "cost": "Gratis 1.000 kredit/bulan (basic = 1 kredit)",
               "docs": "https://docs.tavily.com/documentation/api-credits"},
    "serpapi": {"name": "SerpApi (Google)", "secret": "SERPAPI_API_KEY", "cost": "Paket gratis terbatas; verifikasi di akun",
                "docs": "https://serpapi.com/search-api"},
    "tinyfish_fetch": {"name": "TinyFish TinyFetch", "secret": "TINYFISH_API_KEY", "cost": "Gratis s/d 1.000 URL/hari",
                       "docs": "https://docs.tinyfish.ai/tinyfetch/reference"},
    "firecrawl": {"name": "Firecrawl Scrape v2", "secret": "FIRECRAWL_API_KEY", "cost": "Kredit paket gratis (1 kredit/scrape)",
                  "docs": "https://docs.firecrawl.dev/api-reference/endpoint/scrape"},
    "tinyfish_agent": {"name": "TinyFish Agent (browser)", "secret": "TINYFISH_API_KEY",
                       "cost": "Berbayar (wallet) - tidak diaktifkan tanpa persetujuan biaya", "docs": "https://docs.tinyfish.ai/"},
}


class ProviderRegistry:
    def __init__(self, policies: tuple[ProviderPolicy, ...] = DEFAULT_POLICIES) -> None:
        self._policies = {policy.provider_id: policy for policy in policies}

    def policies(self) -> tuple[ProviderPolicy, ...]:
        return tuple(self._policies.values())

    def get(self, provider_id: str) -> ProviderPolicy | None:
        return self._policies.get(provider_id)

    def status(self) -> tuple[ProviderStatus, ...]:
        return tuple(
            ProviderStatus(provider_id=p.provider_id, capability=p.capability, enabled=p.enabled, mode=p.mode,
                           reason="disabled_by_default" if not p.enabled else "policy_live_capable")
            for p in self._policies.values())

    def require_live_enabled(self, provider_id: str) -> ProviderPolicy:
        policy = self._policies.get(provider_id)
        if policy is None:
            raise KeyError(f"unknown provider: {provider_id}")
        if not policy.enabled or policy.mode is not ProviderMode.LIVE:
            raise PermissionError(f"provider {provider_id} is not enabled for live use")
        return policy
