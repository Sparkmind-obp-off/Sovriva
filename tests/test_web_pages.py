"""Operations console pages served by the Worker (Phase 1)."""
import unittest

from zovrena.web.pages import render_page


class PageTests(unittest.TestCase):
    def test_console_pages_are_html_with_strict_headers(self):
        for path in ("/", "/produk", "/produk/kaos-a", "/keranjang", "/checkout", "/akun", "/akun/pesanan/ord_1",
                     "/app", "/app/", "/app/products/prd_1", "/sign-in", "/sign-up", "/sign-in/factor-one"):
            with self.subTest(path=path):
                status, ctype, body, headers = render_page("GET", path)
                self.assertEqual(status, 200)
                self.assertTrue(ctype.startswith("text/html"))
                csp = headers["Content-Security-Policy"]
                self.assertIn("script-src 'self' https://clerk.zovrena.biz.id", csp)
                self.assertIn("frame-ancestors 'none'", csp)
                self.assertNotIn("unsafe-inline' 'unsafe-eval", csp)
                self.assertEqual(headers["X-Frame-Options"], "DENY")
                self.assertIn("https://cdn.protect.clerk.com", csp)  # Clerk Protect loader (KYdmpAnu fix)
                self.assertIn("https://*.protect.clerk.com", csp)
                self.assertIn("https://*.protect.clerk.com:*", csp)  # Protect probes use ports 8443/18443/2082/992
                self.assertIn("/favicon.svg", body)
                script = "/static/store.js" if not path.startswith(("/app", "/sign-")) else "/app/static/app.js"
                self.assertIn(script, body)
                self.assertNotIn("<script>", body)  # no inline scripts

    def test_static_assets(self):
        status, ctype, body, _ = render_page("GET", "/app/static/app.js")
        self.assertEqual(status, 200)
        self.assertIn("javascript", ctype)
        for needle in ("mountSignIn", "mountSignUp", "mountUserButton", "signOut", "getToken",
                       "/api/v1/auth/config", "/api/v1/me"):
            self.assertIn(needle, body)
        self.assertIn("/npm/@clerk/ui@1/dist/ui.browser.js", body)
        self.assertIn("/npm/@clerk/clerk-js@6/dist/clerk.browser.js", body)
        self.assertNotIn("@clerk/clerk-js@5", body)
        self.assertIn("window.__internal_ClerkUICtor", body)
        status, ctype, _, _ = render_page("GET", "/app/static/app.css")
        self.assertEqual(status, 200)
        self.assertIn("text/css", ctype)

    def test_store_bundle_and_favicon(self):
        status, ctype, body, _ = render_page("GET", "/static/store.js")
        self.assertEqual(status, 200)
        for needle in ("/api/v1/store/products", "/api/v1/store/checkout", "Idempotency-Key", "/api/v1/store/me/orders",
                       "/api/v1/store/cart/quote"):
            self.assertIn(needle, body)
        self.assertNotIn("innerHTML", body)
        status, ctype, body, _ = render_page("GET", "/favicon.svg")
        self.assertEqual(status, 200)
        self.assertIn("svg", ctype)

    def test_ops_console_covers_all_modules(self):
        _, _, js, _ = render_page("GET", "/app/static/app.js")
        for needle in ("/dashboard", "/products", "/categories", "/suppliers", "/pricing/calculate", "/research", "/agents",
                       "/approvals", "/orders", "/providers", "/settings", "/members", "/audit-events", "/decision"):
            self.assertIn(needle, js)
        self.assertNotIn("innerHTML", js)

    def test_no_secrets_in_frontend(self):
        _, _, js, _ = render_page("GET", "/app/static/app.js")
        self.assertNotIn("sk_live", js)
        self.assertNotIn("sk_test", js)

    def test_api_and_unknown_paths_not_handled(self):
        self.assertIsNone(render_page("GET", "/api/v1/me"))
        self.assertIsNone(render_page("GET", "/health"))
        self.assertIsNone(render_page("POST", "/app"))
        self.assertIsNone(render_page("GET", "/wp-admin"))


if __name__ == "__main__":
    unittest.main()
