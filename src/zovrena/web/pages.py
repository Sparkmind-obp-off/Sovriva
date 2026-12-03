"""Route table for storefront pages, Ops console pages and embedded static assets."""
from __future__ import annotations

import html

from .assets import APP_CSS, APP_JS, FAVICON_SVG, STORE_JS

CLERK_FRONTEND_API = "https://clerk.zovrena.biz.id"

# CSP per Clerk's documented requirements for clerk-js plus Clerk Protect
# (bot/fraud protection loader listed in the instance ``protect_config``):
#  - script: Frontend API, Turnstile, Clerk Protect CDN, Cloudflare Web Analytics beacon
#  - connect: Frontend API, Clerk Protect client endpoints, Clerk telemetry, CF beacon
#  - img: product images are operator-supplied HTTPS URLs, so ``https:`` is allowed
# Blocking the Protect loader made Google sign-in fail with an opaque Clerk error code.
CSP = "; ".join([
    "default-src 'self'",
    f"script-src 'self' {CLERK_FRONTEND_API} https://challenges.cloudflare.com https://cdn.protect.clerk.com "
    "https://static.cloudflareinsights.com",
    # Clerk Protect probes ``<id>.client.protect.clerk.com`` on non-standard ports (8443, 18443,
    # 2082, 992 observed in production); a host-source without a port only allows :443.
    f"connect-src 'self' {CLERK_FRONTEND_API} https://*.protect.clerk.com https://*.protect.clerk.com:* "
    "https://cdn.protect.clerk.com "
    "https://clerk-telemetry.com https://cloudflareinsights.com",
    "img-src 'self' https: data: blob:",
    "style-src 'self' 'unsafe-inline'",
    "font-src 'self' data:",
    "worker-src 'self' blob:",
    "frame-src 'self' https://challenges.cloudflare.com https://*.protect.clerk.com",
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

TITLES = {"store": "ZOVRENA - Belanja", "app": "ZOVRENA Ops", "sign-in": "Masuk - ZOVRENA", "sign-up": "Daftar - ZOVRENA"}


def _html(page: str) -> str:
    is_store = page == "store"
    script = "/static/store.js" if is_store else "/app/static/app.js"
    robots = "" if is_store else '<meta name="robots" content="noindex">\n'
    brand_href = "/" if is_store else "/app"
    nav = ('<nav class="store-nav" aria-label="Navigasi toko"><a href="/produk">Katalog</a>'
           '<a href="/keranjang" id="cart-link">Keranjang <span class="badge" id="cart-count">0</span></a>'
           '<a href="/akun" id="account-link">Akun</a></nav>') if is_store else ""
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{html.escape(TITLES[page])}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/app/static/app.css">
<script src="{script}" defer></script>
</head>
<body data-page="{page}">
<a href="#app" class="skip-link">Lewati ke konten</a>
<header class="top">
  <a class="brand" href="{brand_href}">ZOVRENA</a><span class="env" id="env-badge" aria-label="Lingkungan"></span>
  {nav}<span class="spacer"></span><div id="user-button" aria-label="Menu akun"></div>
</header>
<main id="app" tabindex="-1"><noscript>Aktifkan JavaScript untuk menggunakan ZOVRENA.</noscript></main>
<footer class="site-footer"><span>&copy; ZOVRENA &middot; bagian dari VORLANT</span></footer>
</body>
</html>"""


STATIC = {
    "/app/static/app.js": ("application/javascript; charset=utf-8", APP_JS),
    "/static/store.js": ("application/javascript; charset=utf-8", STORE_JS),
    "/app/static/app.css": ("text/css; charset=utf-8", APP_CSS),
    "/favicon.svg": ("image/svg+xml", FAVICON_SVG),
    "/favicon.ico": ("image/svg+xml", FAVICON_SVG),
}

EXACT = {"/": "store", "/produk": "store", "/keranjang": "store", "/checkout": "store", "/akun": "store",
         "/app": "app", "/sign-in": "sign-in", "/sign-up": "sign-up"}
PREFIXES = (("/produk/", "store"), ("/akun/", "store"), ("/app/", "app"), ("/sign-in/", "sign-in"), ("/sign-up/", "sign-up"))


def resolve_page(path: str) -> str | None:
    normalized = path.rstrip("/") or "/"
    if normalized in EXACT:
        return EXACT[normalized]
    if normalized.startswith("/app/static/"):
        return None
    for prefix, page in PREFIXES:
        if normalized.startswith(prefix):
            return page
    return None


def render_page(method: str, path: str):
    """Return (status, content_type, body, headers) or None if not a web route."""
    if method not in ("GET", "HEAD"):
        return None
    normalized = path.rstrip("/") or "/"
    if normalized in STATIC:
        ctype, body = STATIC[normalized]
        return 200, ctype, body, {**SECURITY_HEADERS, "Cache-Control": "public, max-age=300"}
    page = resolve_page(path)
    if page is None:
        return None
    return 200, "text/html; charset=utf-8", _html(page), {**SECURITY_HEADERS, "Cache-Control": "no-store"}
