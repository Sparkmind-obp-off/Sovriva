"""Live provider adapters (official REST APIs). Each adapter is independent and stateless.

Verified against official documentation (2026-12-03):
- Tavily Search      POST https://api.tavily.com/search            Authorization: Bearer <key>
- SerpApi            GET  https://serpapi.com/search.json          api_key query parameter
- TinyFish TinySearch GET https://api.search.tinyfish.ai           X-API-Key: <key>
- TinyFish TinyFetch POST https://api.fetch.tinyfish.ai            X-API-Key: <key>
- Firecrawl Scrape   POST https://api.firecrawl.dev/v2/scrape      Authorization: Bearer <key>

All output is untrusted: search results are labelled hypotheses, extracted pages are labelled
unverified. Errors are normalized to ``ProviderError``; raw bodies and secrets are never surfaced.
"""
from __future__ import annotations

import json
from urllib.parse import urlencode, urlsplit

from .contracts import Capability, ProviderError, ProviderMode, ProviderRequest, ProviderResult
from .http import Transport

HYPOTHESIS = "HYPOTHESIS - not evidence"
UNVERIFIED = "EXTRACTED - unverified provider content"
UNTRUSTED = "untrusted_provider_output"
MAX_CONTENT = 20_000
COUNTRY_NAMES = {"ID": "indonesia", "US": "united states", "SG": "singapore", "MY": "malaysia"}


def http_error(status: int) -> ProviderError:
    if status in (401, 403):
        return ProviderError("auth")
    if status in (402, 432, 433):
        return ProviderError("quota_exceeded")
    if status == 429:
        return ProviderError("rate_limited")
    if status in (400, 404, 405, 422):
        return ProviderError("invalid_request", detail=f"http_{status}")
    if status >= 500 or status == 408:
        return ProviderError("upstream", retryable=True, detail=f"http_{status}")
    return ProviderError("upstream", detail=f"http_{status}")


def _json(status: int, text: str) -> dict:
    if not 200 <= status < 300:
        raise http_error(status)
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise ProviderError("invalid_response") from exc
    if not isinstance(data, dict):
        raise ProviderError("invalid_response")
    return data


def _text(value, limit=500) -> str | None:
    return value.strip()[:limit] if isinstance(value, str) and value.strip() else None


def _https(url) -> str | None:
    if isinstance(url, str) and url.startswith(("https://", "http://")) and len(url) <= 2000:
        return url
    return None


def _domain(url: str | None) -> str | None:
    try:
        return urlsplit(url).hostname if url else None
    except ValueError:
        return None


def search_item(title, url, snippet, published=None) -> dict | None:
    url = _https(url)
    if not url:
        return None
    return {"title": _text(title, 300), "url": url, "snippet": _text(snippet, 800), "source_domain": _domain(url),
            "published_date": _text(published, 40), "label": HYPOTHESIS, "trust": UNTRUSTED}


def require_https_url(request: ProviderRequest) -> str:
    url = request.query.strip()
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or " " in url or len(url) > 2000:
        raise ProviderError("invalid_request", detail="https_url_required")
    return url


class _Base:
    mode = ProviderMode.LIVE

    def __init__(self, transport: Transport):
        self._transport = transport

    def _result(self, items) -> ProviderResult:
        clean = tuple(i for i in items if i)
        return ProviderResult(self.provider_id, self.capability, clean, len(clean), ProviderMode.LIVE)


class TavilySearchAdapter(_Base):
    provider_id = "tavily"
    capability = Capability.WEB_SEARCH
    secret_name = "TAVILY_API_KEY"

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        body = {"query": request.query, "search_depth": "basic", "max_results": request.max_results, "topic": "general",
                "include_answer": False, "include_raw_content": False}
        if request.region in COUNTRY_NAMES:
            body["country"] = COUNTRY_NAMES[request.region]
        status, text = await self._transport("POST", "https://api.tavily.com/search",
                                             {"Authorization": f"Bearer {secret}", "Content-Type": "application/json"}, body)
        data = _json(status, text)
        return self._result(search_item(r.get("title"), r.get("url"), r.get("content"), r.get("published_date"))
                            for r in (data.get("results") or []) if isinstance(r, dict))


class SerpApiSearchAdapter(_Base):
    provider_id = "serpapi"
    capability = Capability.WEB_SEARCH
    secret_name = "SERPAPI_API_KEY"

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        query = urlencode({"engine": "google", "q": request.query, "gl": request.region.lower(), "hl": request.language,
                           "num": request.max_results, "api_key": secret})
        status, text = await self._transport("GET", f"https://serpapi.com/search.json?{query}", {"Accept": "application/json"}, None)
        data = _json(status, text)
        if data.get("error") and not data.get("organic_results"):
            raise ProviderError("upstream", detail="provider_error_field")
        return self._result(search_item(r.get("title"), r.get("link"), r.get("snippet"), r.get("date"))
                            for r in (data.get("organic_results") or [])[:request.max_results] if isinstance(r, dict))


class TinyFishSearchAdapter(_Base):
    provider_id = "tinyfish_search"
    capability = Capability.WEB_SEARCH
    secret_name = "TINYFISH_API_KEY"

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        query = urlencode({"query": request.query, "location": request.region, "language": request.language})
        status, text = await self._transport("GET", f"https://api.search.tinyfish.ai/?{query}",
                                             {"X-API-Key": secret, "Accept": "application/json"}, None)
        data = _json(status, text)
        return self._result(search_item(r.get("title"), r.get("url"), r.get("snippet"), r.get("date"))
                            for r in (data.get("results") or [])[:request.max_results] if isinstance(r, dict))


def extraction_item(url, final_url, title, description, content) -> dict:
    content = content if isinstance(content, str) else ""
    return {"url": url, "final_url": _https(final_url) or url, "title": _text(title, 300),
            "description": _text(description, 800), "content": content[:MAX_CONTENT],
            "truncated": len(content) > MAX_CONTENT, "label": UNVERIFIED, "trust": UNTRUSTED}


class TinyFishFetchAdapter(_Base):
    provider_id = "tinyfish_fetch"
    capability = Capability.WEB_EXTRACTION
    secret_name = "TINYFISH_API_KEY"

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        url = require_https_url(request)
        status, text = await self._transport("POST", "https://api.fetch.tinyfish.ai",
                                             {"X-API-Key": secret, "Content-Type": "application/json"},
                                             {"urls": [url], "format": "markdown"})
        data = _json(status, text)
        results = [r for r in (data.get("results") or []) if isinstance(r, dict)]
        if not results:
            errors = [e for e in (data.get("errors") or []) if isinstance(e, dict)]
            code = (errors[0].get("error") if errors else None) or "empty"
            raise ProviderError("invalid_request" if code in ("invalid_url", "page_not_found") else "upstream",
                                detail=f"fetch_{code}"[:60])
        r = results[0]
        return self._result([extraction_item(url, r.get("final_url"), r.get("title"), r.get("description"), r.get("text"))])


class FirecrawlScrapeAdapter(_Base):
    provider_id = "firecrawl"
    capability = Capability.WEB_EXTRACTION
    secret_name = "FIRECRAWL_API_KEY"

    async def execute(self, request: ProviderRequest, *, secret: str | None = None) -> ProviderResult:
        url = require_https_url(request)
        status, text = await self._transport("POST", "https://api.firecrawl.dev/v2/scrape",
                                             {"Authorization": f"Bearer {secret}", "Content-Type": "application/json"},
                                             {"url": url, "formats": ["markdown"], "onlyMainContent": True, "timeout": 20000})
        data = _json(status, text)
        if data.get("success") is False or not isinstance(data.get("data"), dict):
            raise ProviderError("upstream", detail="scrape_unsuccessful")
        d = data["data"]
        meta = d.get("metadata") if isinstance(d.get("metadata"), dict) else {}
        return self._result([extraction_item(url, meta.get("url") or meta.get("sourceURL"), meta.get("title"),
                                             meta.get("description"), d.get("markdown"))])


ADAPTER_CLASSES = {cls.provider_id: cls for cls in (TinyFishSearchAdapter, TavilySearchAdapter, SerpApiSearchAdapter,
                                                    TinyFishFetchAdapter, FirecrawlScrapeAdapter)}


def make_live_adapters(transport: Transport) -> list:
    return [cls(transport) for cls in ADAPTER_CLASSES.values()]
