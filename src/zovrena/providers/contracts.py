"""Provider-neutral contracts. External providers are never imported by domain code.

Business workflows only see ``ProviderRequest`` -> ``ProviderResult`` through
``zovrena.providers.gateway.ProviderGateway``; provider SDKs, HTTP details and secrets
stay inside adapters. Every provider output is untrusted input.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Protocol


class Capability(StrEnum):
    """Separated capabilities. A provider declares exactly one capability per policy."""
    CHAT = "chat"                              # free-form model inference
    STRUCTURED_OUTPUT = "structured_output"    # schema-constrained model output
    WEB_SEARCH = "web_search"
    WEB_EXTRACTION = "web_extraction"
    BROWSER_AUTOMATION = "browser_automation"
    IMAGE_GENERATION = "image_generation"
    VIDEO_GENERATION = "video_generation"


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
    monthly_request_limit: int = 0  # 0 = no monthly cap (used for providers with monthly free tiers)

    def __post_init__(self) -> None:
        if not self.provider_id.strip():
            raise ValueError("provider_id is required")
        if not 1 <= self.timeout_seconds <= 60:
            raise ValueError("timeout_seconds must be between 1 and 60")
        if not 0 <= self.max_retries <= 3:
            raise ValueError("max_retries must be between 0 and 3")
        if self.daily_request_limit < 0 or self.monthly_request_limit < 0:
            raise ValueError("request limits cannot be negative")
        if self.mode is ProviderMode.LIVE and not self.enabled:
            raise ValueError("live mode requires enabled=True")


@dataclass(frozen=True, slots=True)
class ProviderRequest:
    capability: Capability
    query: str
    max_results: int = 5
    region: str = "ID"     # ISO country (Indonesia-first default)
    language: str = "id"

    def __post_init__(self) -> None:
        if not isinstance(self.query, str) or not self.query.strip() or len(self.query) > 2000:
            raise ValueError("query must be 1-2000 characters")
        if not 1 <= self.max_results <= 20:
            raise ValueError("max_results must be between 1 and 20")


@dataclass(frozen=True, slots=True)
class ProviderResult:
    provider_id: str
    capability: Capability
    items: tuple[dict[str, Any], ...] = ()
    source_count: int = 0
    mode: ProviderMode = ProviderMode.MOCK


class ProviderError(Exception):
    """Normalized provider failure. ``code`` is stable and safe to show/log; no secrets or raw bodies.

    Codes: timeout, rate_limited, upstream, auth, invalid_request, invalid_response,
    quota_exceeded, quota_not_configured, capability_unavailable, live_unavailable, provider_disabled.
    """

    def __init__(self, code: str, *, retryable: bool = False, detail: str = ""):
        super().__init__(f"{code}{':' + detail if detail else ''}")
        self.code, self.retryable, self.detail = code, retryable, detail


class ProviderAdapter(Protocol):
    provider_id: str
    capability: Capability
    mode: ProviderMode
    secret_name: str | None  # Cloudflare secret name (never the value)

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult: ...
