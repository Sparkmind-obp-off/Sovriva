"""Provider-neutral contracts. External providers are never imported by domain code."""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Protocol


class Capability(StrEnum):
    WEB_SEARCH = "web_search"
    WEB_EXTRACTION = "web_extraction"
    BROWSER_AUTOMATION = "browser_automation"


class ProviderMode(StrEnum):
    MOCK = "mock"
    LIVE = "live"


@dataclass(frozen=True, slots=True)
class ProviderPolicy:
    provider_id: str
    capability: Capability
    enabled: bool = False
    mode: ProviderMode = ProviderMode.MOCK
    timeout_seconds: int = 15
    max_retries: int = 0
    daily_request_limit: int = 0

    def __post_init__(self) -> None:
        if not self.provider_id.strip():
            raise ValueError("provider_id is required")
        if not 1 <= self.timeout_seconds <= 60:
            raise ValueError("timeout_seconds must be between 1 and 60")
        if not 0 <= self.max_retries <= 3:
            raise ValueError("max_retries must be between 0 and 3")
        if self.daily_request_limit < 0:
            raise ValueError("daily_request_limit cannot be negative")
        if self.mode is ProviderMode.LIVE and not self.enabled:
            raise ValueError("live mode requires enabled=True")


@dataclass(frozen=True, slots=True)
class ProviderResult:
    provider_id: str
    capability: Capability
    items: tuple[dict[str, Any], ...] = ()
    source_count: int = 0
    mode: ProviderMode = ProviderMode.MOCK


class ProviderAdapter(Protocol):
    provider_id: str
    capability: Capability

    async def execute(self, query: str) -> ProviderResult: ...
