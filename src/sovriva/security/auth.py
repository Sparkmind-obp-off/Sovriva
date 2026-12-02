"""Fail-closed authentication boundary for the Clerk verifier adapter.

This module deliberately does not decode JWTs. A concrete Clerk verifier must
cryptographically verify the signature and claims before returning a Principal.
"""
from __future__ import annotations

from dataclasses import dataclass
from http.cookies import SimpleCookie
from typing import Mapping, Protocol


class AuthenticationError(Exception):
    """Raised when a request has no valid authenticated principal."""


@dataclass(frozen=True, slots=True)
class Principal:
    user_id: str
    session_id: str
    issuer: str
    authorized_party: str | None = None


class ClerkTokenVerifier(Protocol):
    async def verify_session_token(
        self, token: str, *, authorized_parties: tuple[str, ...]
    ) -> Principal: ...


def extract_session_token(headers: Mapping[str, str]) -> str | None:
    """Read a Bearer token, or the Clerk __session cookie for same-origin calls."""
    authorization = next(
        (value for key, value in headers.items() if key.lower() == "authorization"),
        None,
    )
    if authorization:
        scheme, separator, value = authorization.partition(" ")
        if separator and scheme.lower() == "bearer" and value.strip():
            return value.strip()
        raise AuthenticationError("invalid_authorization_header")

    cookie_header = next(
        (value for key, value in headers.items() if key.lower() == "cookie"),
        None,
    )
    if not cookie_header:
        return None
    cookie = SimpleCookie()
    try:
        cookie.load(cookie_header)
    except Exception as exc:
        raise AuthenticationError("invalid_cookie_header") from exc
    morsel = cookie.get("__session")
    return morsel.value if morsel and morsel.value else None


async def authenticate_request(
    headers: Mapping[str, str],
    *,
    verifier: ClerkTokenVerifier,
    authorized_parties: tuple[str, ...],
) -> Principal:
    token = extract_session_token(headers)
    if not token:
        raise AuthenticationError("session_token_required")
    if not authorized_parties:
        raise AuthenticationError("authorized_parties_not_configured")
    try:
        principal = await verifier.verify_session_token(
            token, authorized_parties=authorized_parties
        )
    except Exception as exc:
        raise AuthenticationError("session_token_invalid") from exc
    if not principal.user_id or not principal.session_id or not principal.issuer:
        raise AuthenticationError("verified_principal_incomplete")
    return principal
