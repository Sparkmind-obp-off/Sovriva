"""Phase 1 API: authentication, workspace authorization and isolation (RED first).

Runs the real application router against the real migration 0001 schema in
SQLite. Token verification is exercised end-to-end with locally minted RS256
tokens and the real ClerkSessionVerifier.
"""
import json
import sqlite3
import time
import unittest
from pathlib import Path

from jwt_helpers import ISSUER, ORIGIN, claims, jwks, make_token
from zovrena.http.app import App, HttpRequest
from zovrena.infra.db import SqliteDatabase
from zovrena.security.clerk import JwksCache

MIGRATIONS = sorted((Path(__file__).parents[1] / "migrations").glob("*.sql"))
OWNER, ADMIN, OPERATOR, ANALYST, OUTSIDER = "user_owner", "user_admin", "user_operator", "user_analyst", "user_outsider"


class StaticFetcher:
    def __init__(self, doc=None, error=None):
        self.doc, self.error, self.calls = doc or jwks(), error, 0

    async def __call__(self, url):
        self.calls += 1
        if self.error:
            raise self.error
        return self.doc


def env(**overrides):
    base = {"APP_ENV": "test", "CLERK_ISSUER": ISSUER, "CLERK_AUTHORIZED_PARTIES": ORIGIN,
            "OWNER_CLERK_USER_IDS": OWNER}
    base.update(overrides)
    return {k: v for k, v in base.items() if v is not None}


class ApiTestCase(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("PRAGMA foreign_keys = ON")
        for migration in MIGRATIONS:
            self.conn.executescript(migration.read_text())
        self.db = SqliteDatabase(self.conn)
        self.fetcher = StaticFetcher()
        self.app = self.make_app()

    def tearDown(self):
        self.conn.close()

    def make_app(self, environment=None, fetcher=None):
        environment = environment or env()
        fetcher = fetcher or self.fetcher
        return App(db=self.db, env=environment,
                   jwks_cache_factory=lambda url: JwksCache(url, fetcher))

    async def call(self, method, path, user=None, body=None, token=None, app=None, headers=None):
        hdrs = dict(headers or {})
        if token is None and user is not None:
            token = make_token(claims(sub=user, sid=f"sess_{user}"))
        if token is not None:
            hdrs["authorization"] = f"Bearer {token}"
        raw = json.dumps(body).encode() if body is not None else None
        if raw is not None:
            hdrs["content-type"] = "application/json"
        resp = await (app or self.app).handle(HttpRequest(method=method, path=path, headers=hdrs, body=raw))
        return resp.status, resp.body

    async def bootstrap(self):
        status, body = await self.call("POST", "/api/v1/workspaces", OWNER, {"name": "ZOVRENA", "slug": "zovrena"})
        self.assertEqual(status, 201, body)
        ws = body["data"]["id"]
        for user, role in ((ADMIN, "admin"), (OPERATOR, "operator"), (ANALYST, "analyst")):
            s, b = await self.call("POST", f"/api/v1/workspaces/{ws}/members", OWNER,
                                   {"clerk_user_id": user, "role": role})
            self.assertEqual(s, 201, b)
        return ws


class PublicEndpointTests(ApiTestCase):
    async def test_meta_is_public_and_reports_clerk(self):
        status, body = await self.call("GET", "/api/v1/meta")
        self.assertEqual(status, 200)
        self.assertEqual(body["authentication"], "clerk")

    async def test_auth_config_exposes_only_public_values(self):
        app = self.make_app(env(APP_ENV="production", CLERK_ISSUER=None,
                                CLERK_PUBLISHABLE_KEY="pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk",
                                CLERK_AUTHORIZED_PARTIES="https://app.zovrena.biz.id"))
        status, body = await self.call("GET", "/api/v1/auth/config", app=app)
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["publishable_key"], "pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk")
        self.assertEqual(body["data"]["frontend_api"], "https://clerk.zovrena.biz.id")
        self.assertNotIn("secret", json.dumps(body).lower())

    async def test_unknown_route_404(self):
        status, body = await self.call("GET", "/api/v1/nope")
        self.assertEqual(status, 404)
        self.assertEqual(body["error"]["code"], "resource.not_found")


class AuthenticationTests(ApiTestCase):
    async def test_missing_token_401(self):
        status, body = await self.call("GET", "/api/v1/me")
        self.assertEqual(status, 401)
        self.assertEqual(body["error"]["code"], "auth.session_required")

    async def test_invalid_token_401(self):
        for token in ("garbage", make_token(key="attacker"),
                      make_token(claims(exp=int(time.time()) - 60, nbf=int(time.time()) - 120)),
                      make_token(claims(iss="https://evil.example")),
                      make_token(claims(azp="https://evil.example"))):
            with self.subTest(token=token[:20]):
                status, body = await self.call("GET", "/api/v1/me", token=token)
                self.assertEqual(status, 401)
                self.assertEqual(body["error"]["code"], "auth.session_invalid")

    async def test_malformed_authorization_header_401(self):
        status, _ = await self.call("GET", "/api/v1/me", headers={"authorization": "Basic abc"})
        self.assertEqual(status, 401)

    async def test_missing_configuration_fails_closed_503(self):
        app = self.make_app(env(CLERK_ISSUER=None, CLERK_AUTHORIZED_PARTIES=None))
        status, body = await self.call("GET", "/api/v1/me", OWNER, app=app)
        self.assertEqual(status, 503)
        self.assertEqual(body["error"]["code"], "auth.not_configured")

    async def test_jwks_failure_fails_closed_503(self):
        app = self.make_app(fetcher=StaticFetcher(error=RuntimeError("down")))
        status, body = await self.call("GET", "/api/v1/me", OWNER, app=app)
        self.assertEqual(status, 503)
        self.assertEqual(body["error"]["code"], "auth.verification_unavailable")

    async def test_valid_user_without_membership_gets_empty_me(self):
        status, body = await self.call("GET", "/api/v1/me", OUTSIDER)
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["user_id"], OUTSIDER)
        self.assertEqual(body["data"]["memberships"], [])
        self.assertFalse(body["data"]["can_create_workspace"])

    async def test_client_supplied_user_id_is_ignored(self):
        ws = await self.bootstrap()
        status, _ = await self.call("GET", f"/api/v1/workspaces/{ws}", OUTSIDER,
                                    headers={"x-user-id": OWNER, "x-clerk-user-id": OWNER})
        self.assertEqual(status, 404)


class WorkspaceBootstrapTests(ApiTestCase):
    async def test_only_allowlisted_owner_can_create_workspace(self):
        status, body = await self.call("POST", "/api/v1/workspaces", OUTSIDER, {"name": "X", "slug": "x"})
        self.assertEqual(status, 403)
        self.assertEqual(body["error"]["code"], "authz.forbidden")

    async def test_workspace_creation_disabled_when_allowlist_missing(self):
        app = self.make_app(env(OWNER_CLERK_USER_IDS=None))
        status, _ = await self.call("POST", "/api/v1/workspaces", OWNER, {"name": "X", "slug": "x"}, app=app)
        self.assertEqual(status, 403)

    async def test_owner_creates_workspace_and_owner_membership_with_audit(self):
        ws = await self.bootstrap()
        role = self.conn.execute("SELECT role FROM workspace_members WHERE workspace_id=? AND clerk_user_id=?",
                                 (ws, OWNER)).fetchone()[0]
        self.assertEqual(role, "owner")
        actions = [r[0] for r in self.conn.execute("SELECT action FROM audit_events WHERE workspace_id=?", (ws,))]
        self.assertIn("workspace.created", actions)
        self.assertEqual(actions.count("member.added"), 3)

    async def test_validation_errors_422(self):
        for body in ({}, {"name": "", "slug": "x"}, {"name": "X", "slug": "Bad Slug!"}):
            with self.subTest(body=body):
                status, resp = await self.call("POST", "/api/v1/workspaces", OWNER, body)
                self.assertEqual(status, 422)
                self.assertEqual(resp["error"]["code"], "validation.failed")

    async def test_duplicate_slug_409(self):
        await self.bootstrap()
        status, _ = await self.call("POST", "/api/v1/workspaces", OWNER, {"name": "Again", "slug": "zovrena"})
        self.assertEqual(status, 409)


class AuthorizationTests(ApiTestCase):
    async def test_me_lists_memberships(self):
        ws = await self.bootstrap()
        status, body = await self.call("GET", "/api/v1/me", OPERATOR)
        self.assertEqual(status, 200)
        self.assertEqual(body["data"]["memberships"], [{"workspace_id": ws, "role": "operator",
                                                        "status": "active", "workspace_name": "ZOVRENA"}])

    async def test_every_member_can_read_workspace_and_catalog(self):
        ws = await self.bootstrap()
        for user in (OWNER, ADMIN, OPERATOR, ANALYST):
            for path in ("", "/products", "/suppliers", "/categories"):
                with self.subTest(user=user, path=path):
                    status, _ = await self.call("GET", f"/api/v1/workspaces/{ws}{path}", user)
                    self.assertEqual(status, 200)

    async def test_non_member_gets_404_on_every_workspace_route(self):
        ws = await self.bootstrap()
        for path in ("", "/products", "/suppliers", "/categories", "/members", "/audit-events"):
            with self.subTest(path=path):
                status, body = await self.call("GET", f"/api/v1/workspaces/{ws}{path}", OUTSIDER)
                self.assertEqual(status, 404)
                self.assertEqual(body["error"]["code"], "resource.not_found")

    async def test_insufficient_role_403(self):
        ws = await self.bootstrap()
        cases = [(ANALYST, "GET", "/members", None), (OPERATOR, "GET", "/members", None),
                 (OPERATOR, "GET", "/audit-events", None), (ANALYST, "GET", "/audit-events", None),
                 (OPERATOR, "POST", "/members", {"clerk_user_id": "user_x", "role": "analyst"}),
                 (ANALYST, "POST", "/members", {"clerk_user_id": "user_x", "role": "analyst"})]
        for user, method, path, body in cases:
            with self.subTest(user=user, method=method, path=path):
                status, resp = await self.call(method, f"/api/v1/workspaces/{ws}{path}", user, body)
                self.assertEqual(status, 403)
                self.assertEqual(resp["error"]["code"], "authz.forbidden")

    async def test_denials_are_audited(self):
        ws = await self.bootstrap()
        await self.call("GET", f"/api/v1/workspaces/{ws}/audit-events", ANALYST)
        row = self.conn.execute("SELECT actor_id, details_json FROM audit_events WHERE action='authz.denied'").fetchone()
        self.assertEqual(row[0], f"user:{ANALYST}")
        self.assertEqual(json.loads(row[1])["permission"], "audit.read")

    async def test_admin_cannot_grant_owner_or_admin(self):
        ws = await self.bootstrap()
        for role in ("owner", "admin"):
            with self.subTest(role=role):
                status, _ = await self.call("POST", f"/api/v1/workspaces/{ws}/members", ADMIN,
                                            {"clerk_user_id": f"user_new_{role}", "role": role})
                self.assertEqual(status, 403)
        status, _ = await self.call("POST", f"/api/v1/workspaces/{ws}/members", ADMIN,
                                    {"clerk_user_id": "user_new_op", "role": "operator"})
        self.assertEqual(status, 201)

    async def test_admin_cannot_modify_owner(self):
        ws = await self.bootstrap()
        status, _ = await self.call("PATCH", f"/api/v1/workspaces/{ws}/members/{OWNER}", ADMIN, {"status": "suspended"})
        self.assertEqual(status, 403)

    async def test_last_owner_cannot_be_demoted_or_suspended(self):
        ws = await self.bootstrap()
        for body in ({"role": "admin"}, {"status": "suspended"}):
            with self.subTest(body=body):
                status, resp = await self.call("PATCH", f"/api/v1/workspaces/{ws}/members/{OWNER}", OWNER, body)
                self.assertEqual(status, 409)
                self.assertEqual(resp["error"]["code"], "member.last_owner")

    async def test_suspended_member_loses_access(self):
        ws = await self.bootstrap()
        status, _ = await self.call("PATCH", f"/api/v1/workspaces/{ws}/members/{OPERATOR}", OWNER, {"status": "suspended"})
        self.assertEqual(status, 200)
        status, _ = await self.call("GET", f"/api/v1/workspaces/{ws}/products", OPERATOR)
        self.assertEqual(status, 404)

    async def test_customer_role_cannot_be_granted_for_operations(self):
        ws = await self.bootstrap()
        status, _ = await self.call("POST", f"/api/v1/workspaces/{ws}/members", OWNER,
                                    {"clerk_user_id": "user_c", "role": "customer"})
        self.assertEqual(status, 422)

    async def test_owner_reads_members_and_audit(self):
        ws = await self.bootstrap()
        status, body = await self.call("GET", f"/api/v1/workspaces/{ws}/members", ADMIN)
        self.assertEqual(status, 200)
        self.assertEqual(len(body["data"]), 4)
        status, body = await self.call("GET", f"/api/v1/workspaces/{ws}/audit-events", OWNER)
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(body["data"]), 4)


class IsolationTests(ApiTestCase):
    async def test_cross_workspace_data_is_never_exposed(self):
        ws_a = await self.bootstrap()
        # Second workspace owned by a different allowlisted owner.
        app = self.make_app(env(OWNER_CLERK_USER_IDS=f"{OWNER},user_owner_b"))
        status, body = await self.call("POST", "/api/v1/workspaces", "user_owner_b", {"name": "B", "slug": "b"}, app=app)
        ws_b = body["data"]["id"]
        self.conn.execute("INSERT INTO products (id, workspace_id, title, slug, created_by) VALUES "
                          "('prd_b', ?, 'Secret B product', 'secret-b', 'user_owner_b')", (ws_b,))
        self.conn.execute("INSERT INTO suppliers (id, workspace_id, name) VALUES ('sup_b', ?, 'Supplier B')", (ws_b,))
        # Owner of A sees nothing from B, and cannot reach B's routes.
        status, body = await self.call("GET", f"/api/v1/workspaces/{ws_a}/products", OWNER, app=app)
        self.assertEqual(body["data"], [])
        for path in ("/products", "/suppliers", "/members"):
            status, _ = await self.call("GET", f"/api/v1/workspaces/{ws_b}{path}", OWNER, app=app)
            self.assertEqual(status, 404)
        # Owner of A cannot add himself to B or modify B's members.
        status, _ = await self.call("POST", f"/api/v1/workspaces/{ws_b}/members", OWNER,
                                    {"clerk_user_id": OWNER, "role": "admin"}, app=app)
        self.assertEqual(status, 404)
        status, body = await self.call("GET", f"/api/v1/workspaces/{ws_b}/products", "user_owner_b", app=app)
        self.assertEqual([p["id"] for p in body["data"]], ["prd_b"])


if __name__ == "__main__":
    unittest.main()
