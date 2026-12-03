"""ZOVRENA API application (runtime-independent).

The Worker entrypoint converts Cloudflare requests into ``HttpRequest`` and
renders ``HttpResponse``; tests drive ``App.handle`` directly against SQLite.

Security model (Phase 1):
- Identity comes only from a verified Clerk session token (fail closed).
- Workspace access comes only from ``workspace_members`` rows (server-side).
- Non-members get 404 for any workspace route (no existence leak).
- Members lacking a permission get 403 and the denial is audited.
- Workspace creation is restricted to Clerk user ids in OWNER_CLERK_USER_IDS.
"""
from __future__ import annotations

import json
import re
import secrets
import time
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable, Mapping

from ..infra.db import ConstraintViolation, Database, DatabaseError
from ..security.auth import AuthenticationError, Principal, authenticate_request
from ..security.authz import OPERATIONS_ROLES, can_manage_member, has_permission
from ..security.clerk import (
    ClerkConfig,
    ClerkConfigError,
    ClerkSessionVerifier,
    JwksCache,
    TokenVerificationError,
    load_clerk_config,
)

EXPECTED_TABLES = frozenset({
    "workspaces", "workspace_members", "categories", "suppliers",
    "products", "supplier_offers", "approval_requests", "audit_events",
})
MAX_BODY_BYTES = 64 * 1024
SLUG_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,78}[a-z0-9])?$")
CLERK_USER_ID_RE = re.compile(r"^user_[A-Za-z0-9_]{1,64}$")
CORRELATION_RE = re.compile(r"^[A-Za-z0-9._-]{8,64}$")
WS_ROUTE = re.compile(r"^/api/v1/workspaces/(?P<ws>[A-Za-z0-9_-]{1,64})(?P<rest>/.*)?$")
LIST_LIMIT = 100


from .base import ApiError, Context, HttpRequest, HttpResponse, Membership, new_id, now_iso  # noqa: F401
from .ops import OpsMixin
from .providers_api import ProvidersMixin
from .store import StoreMixin


class App(OpsMixin, ProvidersMixin, StoreMixin):
    def __init__(self, *, db: Database, env: Mapping[str, Any],
                 jwks_cache_factory: Callable[[str], JwksCache]):
        self.db = db
        self.env = env
        self._jwks_cache_factory = jwks_cache_factory
        self._config: ClerkConfig | None = None
        self._config_error: ClerkConfigError | None = None
        try:
            self._config = load_clerk_config(env)
        except ClerkConfigError as exc:
            self._config_error = exc

    # ------------------------------------------------------------------ entry
    async def handle(self, request: HttpRequest) -> HttpResponse:
        headers = {k.lower(): v for k, v in request.headers.items()}
        request.headers = headers
        supplied = headers.get("x-correlation-id", "")
        ctx = Context(request, supplied if CORRELATION_RE.match(supplied) else new_id("cor"))
        try:
            if request.method == "OPTIONS":
                response = HttpResponse(204, None)
            else:
                response = await self._route(ctx)
        except ApiError as err:
            response = HttpResponse(err.status, {"error": {
                "code": err.code, "message": err.message, "details": err.details,
                "correlation_id": ctx.correlation_id}})
        except Exception as exc:  # never leak internals to clients; log server-side only
            import traceback

            print(f"internal_error {ctx.correlation_id} {type(exc).__name__}: "
                  + traceback.format_exc()[-1200:].replace("\n", " | "))
            response = HttpResponse(500, {"error": {
                "code": "internal", "message": "Terjadi kesalahan.", "details": {},
                "correlation_id": ctx.correlation_id}})
        response.headers.setdefault("Cache-Control", "no-store")
        response.headers["X-Correlation-Id"] = ctx.correlation_id
        response.headers.update(self._cors_headers(headers.get("origin")))
        return response

    def _cors_headers(self, origin: str | None) -> dict[str, str]:
        if not origin or not self._config or origin.rstrip("/") not in self._config.authorized_parties:
            return {"Vary": "Origin"}
        return {
            "Access-Control-Allow-Origin": origin.rstrip("/"),
            "Access-Control-Allow-Methods": "GET, POST, PATCH, PUT, OPTIONS",
            "Access-Control-Allow-Headers": "Authorization, Content-Type, X-Correlation-Id, Idempotency-Key",
            "Access-Control-Expose-Headers": "X-Correlation-Id",
            "Access-Control-Max-Age": "600",
            "Vary": "Origin",
        }

    async def _route(self, ctx: Context) -> HttpResponse:
        method, path = ctx.request.method, ctx.request.path.rstrip("/") or "/"
        if method == "GET" and path == "/health":
            return await self.health()
        if method == "POST" and (vm := re.fullmatch(r"/api/v1/internal/providers/([a-z_]{1,40})/verify", path)):
            return await self.internal_provider_verify(ctx, vm.group(1))
        if method == "GET" and path == "/api/v1/meta":
            return HttpResponse(200, self.meta())
        if method == "GET" and path == "/api/v1/auth/config":
            return self.auth_config()
        if path == "/api/v1/me" and method == "GET":
            return await self.me(await self.authenticate(ctx))
        if path == "/api/v1/workspaces" and method == "POST":
            return await self.create_workspace(ctx, await self.authenticate(ctx))

        if path.startswith("/api/v1/store/"):
            response = await self.store_route(ctx, method, path)
            if response is not None:
                return response
            raise ApiError(404, "resource.not_found", "Resource tidak ditemukan.")

        match = WS_ROUTE.match(path)
        if match:
            principal = await self.authenticate(ctx)
            ws, rest = match.group("ws"), match.group("rest") or ""
            membership = await self.membership(ws, principal)
            return await self._workspace_route(ctx, membership, method, rest)
        raise ApiError(404, "resource.not_found", "Resource tidak ditemukan.")

    async def _workspace_route(self, ctx: Context, m: Membership, method: str, rest: str) -> HttpResponse:
        if rest == "" and method == "GET":
            await self.require(ctx, m, "workspace.read")
            return await self.get_workspace(m)
        if rest == "/members" and method == "GET":
            await self.require(ctx, m, "members.read")
            return await self.list_members(m)
        if rest == "/members" and method == "POST":
            await self.require(ctx, m, "members.manage")
            return await self.add_member(ctx, m)
        member_match = re.match(r"^/members/(?P<uid>[A-Za-z0-9_]{1,80})$", rest)
        if member_match and method == "PATCH":
            await self.require(ctx, m, "members.manage")
            return await self.update_member(ctx, m, member_match.group("uid"))
        if rest == "/audit-events" and method == "GET":
            await self.require(ctx, m, "audit.read")
            return await self.list_audit(m)
        response = await self.ops_route(ctx, m, method, rest)
        if response is not None:
            return response
        raise ApiError(404, "resource.not_found", "Resource tidak ditemukan.")

    # ---------------------------------------------------------- public routes
    async def health(self) -> HttpResponse:
        base = {"service": "zovrena-api", "provider_mode": "live" if self.providers_live_allowed() else "mock",
                "authentication": "configured" if self._config else "not_configured"}
        try:
            rows = await self.db.all(
                "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' "
                "AND name NOT LIKE '_cf_%'")
        except Exception as exc:  # logged (type only) for operators; never returned to clients
            print(f"health.db_error {type(exc).__name__}: {str(exc)[:300]}")
            return HttpResponse(503, {**base, "status": "degraded", "database": "unavailable"})
        names = {r["name"] for r in rows}
        missing = sorted(EXPECTED_TABLES - names)
        if missing:
            return HttpResponse(503, {**base, "status": "degraded", "database": "connected", "missing_tables": missing})
        return HttpResponse(200, {**base, "status": "ok", "database": "connected", "schema": ("0004_provider_operations" if "provider_calls" in names else "0003_agent_checkpoints"
                       if "langgraph_checkpoints" in names else "0002_commerce_os" if "orders" in names else "0001_commerce_core")})

    def meta(self) -> dict:
        return {"product": "ZOVRENA", "platform": "Agentic Multi-Category Commerce", "api_version": "v1",
                "authentication": "clerk", "authentication_ready": self._config is not None,
                "provider_mode": "live" if self.providers_live_allowed() else "mock", "payment_mode": "manual", "agent_engine": "langgraph",
                "storefront_configured": bool(str(self.env.get("STOREFRONT_WORKSPACE_ID") or "").strip())}

    def auth_config(self) -> HttpResponse:
        if not self._config:
            raise ApiError(503, "auth.not_configured", "Autentikasi belum dikonfigurasi.")
        return HttpResponse(200, {"data": {
            "provider": "clerk",
            "publishable_key": self._config.publishable_key,
            "frontend_api": self._config.issuer,
            "environment": self._config.environment,
        }})

    # ----------------------------------------------------------------- auth
    async def authenticate(self, ctx: Context) -> Principal:
        if not self._config:
            raise ApiError(503, "auth.not_configured", "Autentikasi belum dikonfigurasi.")
        verifier = ClerkSessionVerifier(self._config, self._jwks_cache_factory(self._config.jwks_url))
        try:
            principal = await authenticate_request(
                ctx.request.headers, verifier=verifier, authorized_parties=self._config.authorized_parties)
        except AuthenticationError as exc:
            cause = exc.__cause__
            if isinstance(cause, TokenVerificationError) and str(cause) in ("jwks_unavailable", "jwks_invalid"):
                raise ApiError(503, "auth.verification_unavailable",
                               "Verifikasi sesi sementara tidak tersedia.") from exc
            if str(exc) == "session_token_required":
                raise ApiError(401, "auth.session_required", "Silakan masuk terlebih dahulu.") from exc
            raise ApiError(401, "auth.session_invalid", "Sesi tidak valid atau sudah berakhir.") from exc
        ctx.principal = principal
        return principal

    def owner_allowlist(self) -> frozenset[str]:
        raw = str(self.env.get("OWNER_CLERK_USER_IDS") or "")
        return frozenset(v.strip() for v in raw.split(",") if CLERK_USER_ID_RE.match(v.strip()))

    async def membership(self, workspace_id: str, principal: Principal) -> Membership:
        row = await self.db.first(
            "SELECT m.role AS role FROM workspace_members m JOIN workspaces w ON w.id = m.workspace_id "
            "WHERE m.workspace_id = ? AND m.clerk_user_id = ? AND m.status = 'active' AND w.status = 'active'",
            (workspace_id, principal.user_id))
        if not row or row["role"] not in OPERATIONS_ROLES:
            raise ApiError(404, "resource.not_found", "Resource tidak ditemukan.")
        return Membership(workspace_id, principal.user_id, row["role"])

    async def require(self, ctx: Context, m: Membership, permission: str) -> None:
        if has_permission(m.role, permission):
            return
        await self.audit_denied(ctx, m, permission)
        raise ApiError(403, "authz.forbidden", "Anda tidak memiliki akses untuk tindakan ini.")

    # ----------------------------------------------------------------- audit
    def audit_statement(self, ctx: Context, workspace_id: str, action: str, resource_type: str,
                        resource_id: str | None, details: dict) -> tuple[str, tuple]:
        actor = f"user:{ctx.principal.user_id}" if ctx.principal else "system"
        return ("INSERT INTO audit_events (id, workspace_id, actor_id, action, resource_type, resource_id, "
                "correlation_id, details_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (new_id("aud"), workspace_id, actor, action, resource_type, resource_id, ctx.correlation_id,
                 json.dumps(details, separators=(",", ":"))))

    async def audit_denied(self, ctx: Context, m: Membership, permission: str) -> None:
        try:
            await self.db.batch([self.audit_statement(
                ctx, m.workspace_id, "authz.denied", "permission", None,
                {"permission": permission, "role": m.role, "method": ctx.request.method,
                 "path": ctx.request.path})])
        except DatabaseError:
            pass  # denial still enforced even if audit write fails

    # -------------------------------------------------------------- helpers
    def json_body(self, ctx: Context) -> dict:
        raw = ctx.request.body or b""
        if len(raw) > MAX_BODY_BYTES:
            raise ApiError(413, "request.too_large", "Permintaan terlalu besar.")
        try:
            value = json.loads(raw.decode("utf-8") or "null")
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ApiError(400, "request.malformed", "Format JSON tidak valid.")
        if not isinstance(value, dict):
            raise ApiError(422, "validation.failed", "Body harus berupa objek JSON.")
        return value

    @staticmethod
    def invalid(errors: list[dict]) -> ApiError:
        return ApiError(422, "validation.failed", "Data tidak valid.", {"errors": errors})

    # -------------------------------------------------------------- handlers
    async def me(self, principal: Principal) -> HttpResponse:
        rows = await self.db.all(
            "SELECT m.workspace_id AS workspace_id, m.role AS role, m.status AS status, w.name AS workspace_name "
            "FROM workspace_members m JOIN workspaces w ON w.id = m.workspace_id "
            "WHERE m.clerk_user_id = ? AND m.status = 'active' AND w.status = 'active' "
            "AND m.role IN ('owner','admin','operator','analyst') ORDER BY w.name", (principal.user_id,))
        return HttpResponse(200, {"data": {
            "user_id": principal.user_id, "session_id": principal.session_id,
            "memberships": rows, "can_create_workspace": principal.user_id in self.owner_allowlist()}})

    async def create_workspace(self, ctx: Context, principal: Principal) -> HttpResponse:
        if principal.user_id not in self.owner_allowlist():
            raise ApiError(403, "authz.forbidden", "Hanya pemilik terdaftar yang dapat membuat workspace.")
        body = self.json_body(ctx)
        name, slug = body.get("name"), body.get("slug")
        errors = []
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 120:
            errors.append({"field": "name", "code": "length_1_120"})
        if not isinstance(slug, str) or not SLUG_RE.match(slug):
            errors.append({"field": "slug", "code": "invalid_slug"})
        if errors:
            raise self.invalid(errors)
        ws_id = new_id("ws")
        try:
            await self.db.batch([
                ("INSERT INTO workspaces (id, name, slug) VALUES (?, ?, ?)", (ws_id, name.strip(), slug)),
                ("INSERT INTO workspace_members (workspace_id, clerk_user_id, role, status) VALUES (?, ?, 'owner', 'active')",
                 (ws_id, principal.user_id)),
                self.audit_statement(ctx, ws_id, "workspace.created", "workspace", ws_id,
                                     {"name": name.strip(), "slug": slug}),
            ])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "Slug workspace sudah digunakan.")
        return HttpResponse(201, {"data": {"id": ws_id, "name": name.strip(), "slug": slug, "role": "owner"}})

    async def get_workspace(self, m: Membership) -> HttpResponse:
        row = await self.db.first("SELECT id, name, slug, status, created_at FROM workspaces WHERE id = ?",
                                  (m.workspace_id,))
        return HttpResponse(200, {"data": {**row, "role": m.role}})

    CATALOG_QUERIES = {
        "products": "SELECT id, title, slug, status, category_id, currency, created_at, updated_at FROM products",
        "suppliers": "SELECT id, name, status, fulfillment_model, country_code, created_at FROM suppliers",
        "categories": "SELECT id, name, slug, parent_id, status, created_at FROM categories",
    }

    async def list_catalog(self, m: Membership, resource: str) -> HttpResponse:
        rows = await self.db.all(
            f"{self.CATALOG_QUERIES[resource]} WHERE workspace_id = ? ORDER BY created_at DESC, id LIMIT ?",
            (m.workspace_id, LIST_LIMIT))
        return HttpResponse(200, {"data": rows})

    async def list_members(self, m: Membership) -> HttpResponse:
        rows = await self.db.all(
            "SELECT clerk_user_id, role, status, created_at FROM workspace_members WHERE workspace_id = ? "
            "ORDER BY created_at, clerk_user_id LIMIT ?", (m.workspace_id, LIST_LIMIT))
        return HttpResponse(200, {"data": rows})

    async def add_member(self, ctx: Context, m: Membership) -> HttpResponse:
        body = self.json_body(ctx)
        user_id, role = body.get("clerk_user_id"), body.get("role")
        errors = []
        if not isinstance(user_id, str) or not CLERK_USER_ID_RE.match(user_id):
            errors.append({"field": "clerk_user_id", "code": "invalid_clerk_user_id"})
        if role not in OPERATIONS_ROLES:
            errors.append({"field": "role", "code": "invalid_role"})
        if errors:
            raise self.invalid(errors)
        if not can_manage_member(m.role, None, role):
            await self.audit_denied(ctx, m, f"members.grant.{role}")
            raise ApiError(403, "authz.forbidden", "Anda tidak dapat memberikan peran ini.")
        try:
            await self.db.batch([
                ("INSERT INTO workspace_members (workspace_id, clerk_user_id, role, status) VALUES (?, ?, ?, 'active')",
                 (m.workspace_id, user_id, role)),
                self.audit_statement(ctx, m.workspace_id, "member.added", "workspace_member", user_id, {"role": role}),
            ])
        except ConstraintViolation:
            raise ApiError(409, "resource.conflict", "Pengguna sudah menjadi anggota workspace ini.")
        return HttpResponse(201, {"data": {"clerk_user_id": user_id, "role": role, "status": "active"}})

    async def update_member(self, ctx: Context, m: Membership, target_id: str) -> HttpResponse:
        body = self.json_body(ctx)
        new_role, new_status = body.get("role"), body.get("status")
        errors = []
        if new_role is None and new_status is None:
            errors.append({"field": "role", "code": "role_or_status_required"})
        if new_role is not None and new_role not in OPERATIONS_ROLES:
            errors.append({"field": "role", "code": "invalid_role"})
        if new_status is not None and new_status not in ("active", "suspended"):
            errors.append({"field": "status", "code": "invalid_status"})
        if errors:
            raise self.invalid(errors)
        target = await self.db.first(
            "SELECT role, status FROM workspace_members WHERE workspace_id = ? AND clerk_user_id = ?",
            (m.workspace_id, target_id))
        if not target:
            raise ApiError(404, "resource.not_found", "Anggota tidak ditemukan.")
        if not can_manage_member(m.role, target["role"], new_role):
            await self.audit_denied(ctx, m, "members.manage_privileged")
            raise ApiError(403, "authz.forbidden", "Anda tidak dapat mengubah anggota ini.")
        role = new_role or target["role"]
        status = new_status or target["status"]
        if target["role"] == "owner" and (role != "owner" or status != "active"):
            owners = await self.db.first(
                "SELECT COUNT(*) AS n FROM workspace_members WHERE workspace_id = ? AND role = 'owner' AND status = 'active'",
                (m.workspace_id,))
            if owners["n"] <= 1:
                raise ApiError(409, "member.last_owner", "Workspace harus memiliki minimal satu pemilik aktif.")
        await self.db.batch([
            ("UPDATE workspace_members SET role = ?, status = ? WHERE workspace_id = ? AND clerk_user_id = ?",
             (role, status, m.workspace_id, target_id)),
            self.audit_statement(ctx, m.workspace_id, "member.updated", "workspace_member", target_id,
                                 {"before": {"role": target["role"], "status": target["status"]},
                                  "after": {"role": role, "status": status}}),
        ])
        return HttpResponse(200, {"data": {"clerk_user_id": target_id, "role": role, "status": status}})

    async def list_audit(self, m: Membership) -> HttpResponse:
        rows = await self.db.all(
            "SELECT id, actor_id, action, resource_type, resource_id, correlation_id, details_json, created_at "
            "FROM audit_events WHERE workspace_id = ? ORDER BY created_at DESC, id DESC LIMIT ?",
            (m.workspace_id, LIST_LIMIT))
        for row in rows:
            try:
                row["details"] = json.loads(row.pop("details_json") or "{}")
            except json.JSONDecodeError:
                row["details"] = {}
        return HttpResponse(200, {"data": rows})
