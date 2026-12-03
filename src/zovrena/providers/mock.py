"""Deterministic mock adapters (Rp0, no network). Default for every capability that has one."""
from __future__ import annotations

from .contracts import Capability, ProviderError, ProviderMode, ProviderRequest, ProviderResult

HYPOTHESIS_LABEL = "HYPOTHESIS - not evidence"


class MockSearchAdapter:
    provider_id = "mock_search"
    capability = Capability.WEB_SEARCH
    mode = ProviderMode.MOCK
    secret_name = None

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        keyword = request.query.strip()
        statements = (
            f"Permintaan untuk '{keyword}' belum diverifikasi: periksa jumlah terjual dan ulasan di marketplace secara manual.",
            f"Bandingkan minimal 5 listing pesaing untuk '{keyword}' (harga, rating, keluhan utama).",
            "Penyedia riset eksternal nonaktif (kebijakan Rp0); butir ini dibuat dari template, bukan data pasar.",
        )
        items = tuple({"statement": s, "label": HYPOTHESIS_LABEL, "trust": "untrusted_provider_output"}
                      for s in statements[:request.max_results])
        return ProviderResult(self.provider_id, self.capability, items, 0, ProviderMode.MOCK)


class MockExtractionAdapter:
    """Contract fixture for extraction providers (e.g. Firecrawl). Never fetches the URL."""
    provider_id = "mock_extraction"
    capability = Capability.WEB_EXTRACTION
    mode = ProviderMode.MOCK
    secret_name = None

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        url = request.query.strip()
        if not url.startswith("https://") or " " in url or len(url) > 500:
            raise ProviderError("invalid_request", detail="https_url_required")
        item = {"url": url, "title": None, "content": "", "label": HYPOTHESIS_LABEL,
                "trust": "untrusted_provider_output", "note": "mock: halaman tidak diambil (Rp0)"}
        return ProviderResult(self.provider_id, self.capability, (item,), 0, ProviderMode.MOCK)


DEFAULT_MOCKS = (MockSearchAdapter(), MockExtractionAdapter())
