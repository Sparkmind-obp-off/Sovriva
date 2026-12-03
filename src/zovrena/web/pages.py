"""Route table for the Ops console pages and static assets."""
from __future__ import annotations

from .assets import APP_CSS, APP_JS

CLERK_FRONTEND_API = "https://clerk.zovrena.biz.id"

# CSP per Clerk's documented requirements for clerk-js: scripts and API calls
# to the Frontend API, Cloudflare Turnstile bot protection, Clerk image CDN,
# blob workers, and inline styles injected by Clerk components.
CSP = "; ".join([
    "default-src 'self'",
    f"script-src 'self' {CLERK_FRONTEND_API} https://challenges.cloudflare.com",
    f"connect-src 'self' {CLERK_FRONTEND_API}",
    "img-src 'self' https://img.clerk.com data:",
    "style-src 'self' 'unsafe-inline'",
    "worker-src 'self' blob:",
    "frame-src https://challenges.cloudflare.com",
    "form-action 'self'",
    "base-uri 'none'",
    "object-src 'none'",
    "frame-ancestors 'none'",
])

SECURITY_HEADERS = {
    "Content-Security-Policy": CSP,
    "X-Frame-Options": "DENY",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    "Strict-Transport-Security": "max-age=86400",
}

TITLES = {"home": "ZOVRENA", "app": "ZOVRENA Ops", "sign-in": "Masuk - ZOVRENA", "sign-up": "Daftar - ZOVRENA"}


def _html(page: str) -> str:
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{TITLES[page]}</title>
<link rel="stylesheet" href="/app/static/app.css">
<script src="/app/static/app.js" defer></script>
</head>
<body data-page="{page}">
<a href="#app" class="muted" style="position:absolute;left:-999px">Lewati ke konten</a>
<header class="top">
  <a class="brand" href="/app">ZOVRENA</a><span class="env" id="env-badge" aria-label="Lingkungan"></span>
  <span class="spacer"></span><div id="user-button" aria-label="Menu akun"></div>
</header>
<main id="app" tabindex="-1"><noscript>Aktifkan JavaScript untuk menggunakan konsol ZOVRENA.</noscript></main>
</body>
</html>"""


ROUTES = {"/": "home", "/app": "app", "/sign-in": "sign-in", "/sign-up": "sign-up"}


def render_page(method: str, path: str):
    """Return (status, content_type, body, headers) or None if not a web route."""
    if method not in ("GET", "HEAD"):
        return None
    normalized = path.rstrip("/") or "/"
    if normalized == "/app/static/app.js":
        return 200, "application/javascript; charset=utf-8", APP_JS, {**SECURITY_HEADERS, "Cache-Control": "public, max-age=300"}
    if normalized == "/app/static/app.css":
        return 200, "text/css; charset=utf-8", APP_CSS, {**SECURITY_HEADERS, "Cache-Control": "public, max-age=300"}
    page = ROUTES.get(normalized)
    if page is None and normalized.startswith(("/sign-in/", "/sign-up/")):
        page = normalized.split("/")[1]  # Clerk multi-step routes (e.g. /sign-in/factor-one)
    if page is None:
        return None
    return 200, "text/html; charset=utf-8", _html(page), {**SECURITY_HEADERS, "Cache-Control": "no-store"}
