"""Cloudflare Python Worker entrypoint for zovrena-api.

Thin adapter: converts the Workers request into ``HttpRequest``, delegates to
the runtime-independent ``App`` and renders the response. Web pages for the
operations console are served from the same origin so session tokens carry
this origin as ``azp``.
"""
import json
from urllib.parse import parse_qsl, urlsplit

from workers import Response, WorkerEntrypoint

from zovrena.http.app import App, HttpRequest
from zovrena.infra.db import D1Database
from zovrena.security.clerk import JwksCache
from zovrena.web.pages import render_page

ENV_KEYS = ("APP_ENV", "CLERK_PUBLISHABLE_KEY", "CLERK_ISSUER", "CLERK_AUTHORIZED_PARTIES", "OWNER_CLERK_USER_IDS",
            "STOREFRONT_WORKSPACE_ID", "PROVIDERS_LIVE_ENABLED", "PROVIDERS_KILL_SWITCH", "OPS_VERIFY_TOKEN",
            "TAVILY_API_KEY", "SERPAPI_API_KEY", "TINYFISH_API_KEY", "FIRECRAWL_API_KEY")

# Per-isolate JWKS caches survive across requests handled by the same isolate.
_JWKS_CACHES: dict[str, JwksCache] = {}


async def _fetch_json(url: str):
    import js  # type: ignore

    response = await js.fetch(url, headers=js.Object.fromEntries([["Accept", "application/json"]]))
    if not response.ok:
        raise RuntimeError(f"jwks_http_{response.status}")
    return json.loads(str(await response.text()))


def _jwks_cache(url: str) -> JwksCache:
    cache = _JWKS_CACHES.get(url)
    if cache is None:
        cache = _JWKS_CACHES[url] = JwksCache(url, _fetch_json)
    return cache


def _env_dict(env) -> dict:
    values = {}
    for key in ENV_KEYS:
        value = getattr(env, key, None)
        if value is not None:
            values[key] = str(value)
    return values


def _headers(request) -> dict:
    result = {}
    try:
        for key, value in request.headers.items():
            result[str(key).lower()] = str(value)
    except AttributeError:  # JsProxy Headers fallback
        import js  # type: ignore

        for key, value in js.Array["from"](request.headers.entries()).to_py():
            result[str(key).lower()] = str(value)
    return result


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        parts = urlsplit(request.url)
        path = parts.path
        query = dict(parse_qsl(parts.query)[:20])
        method = str(request.method).upper()

        page = render_page(method, path)
        if page is not None:
            status, content_type, body, extra = page
            return Response(body, status=status, headers={"Content-Type": content_type, **extra})

        body = None
        if method in ("POST", "PATCH", "PUT"):
            body = (await request.text()).encode("utf-8")
        app = App(db=D1Database(self.env.DB), env=_env_dict(self.env), jwks_cache_factory=_jwks_cache)
        result = await app.handle(HttpRequest(method=method, path=path, headers=_headers(request), body=body, query=query))
        headers = {**result.headers}
        if result.body is None:
            return Response("", status=result.status, headers=headers)
        headers["Content-Type"] = "application/json; charset=utf-8"
        return Response(result.encoded(), status=result.status, headers=headers)
