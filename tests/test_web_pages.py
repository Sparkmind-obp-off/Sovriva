"""Operations console pages served by the Worker (Phase 1)."""
import unittest

from zovrena.web.pages import render_page


class PageTests(unittest.TestCase):
    def test_console_pages_are_html_with_strict_headers(self):
        for path in ("/", "/app", "/app/", "/sign-in", "/sign-up"):
            with self.subTest(path=path):
                status, ctype, body, headers = render_page("GET", path)
                self.assertEqual(status, 200)
                self.assertTrue(ctype.startswith("text/html"))
                csp = headers["Content-Security-Policy"]
                self.assertIn("script-src 'self' https://clerk.zovrena.biz.id", csp)
                self.assertIn("frame-ancestors 'none'", csp)
                self.assertNotIn("unsafe-inline' 'unsafe-eval", csp)
                self.assertEqual(headers["X-Frame-Options"], "DENY")
                self.assertIn("/app/static/app.js", body)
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

    def test_no_secrets_in_frontend(self):
        _, _, js, _ = render_page("GET", "/app/static/app.js")
        self.assertNotIn("sk_live", js)
        self.assertNotIn("sk_test", js)

    def test_api_and_unknown_paths_not_handled(self):
        self.assertIsNone(render_page("GET", "/api/v1/me"))
        self.assertIsNone(render_page("GET", "/health"))
        self.assertIsNone(render_page("POST", "/app"))


if __name__ == "__main__":
    unittest.main()
