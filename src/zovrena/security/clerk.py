"""Clerk session-token verification for Python Workers.

Design (evidence: Clerk publishes JWKS at <frontend-api>/.well-known/jwks.json;
production instance verified at https://clerk.zovrena.biz.id on 2026-12-02):

- The issuer (Clerk Frontend API URL) is derived from the publishable key,
  which is public by design. No secret key is needed to verify sessions.
- Signing keys come from the instance JWKS, cached per isolate, refreshed on
  TTL expiry or on an unknown ``kid`` (bounded, to resist kid-flooding).
- Claims verified: signature (RS256 only), iss, exp, nbf (with small leeway),
  azp in the configured authorized parties, sub and sid present, and sessions
  in "pending" status rejected.
- Any configuration gap or JWKS failure fails closed.
"""
from __future__ import annotations

import base64
import binascii
import time
from dataclasses import dataclass
from typing import Any, Awaitable, Callable, Mapping
from urllib.parse import urlsplit

from .auth import Principal
from .jwt_rs256 import JwksError, JwtError, RsaPublicKey, decode_unverified, parse_jwks, verify_rs256_signature

CLOCK_SKEW_SECONDS = 5
JWKS_TTL_SECONDS = 3600
MAX_FORCED_REFRESHES_PER_MINUTE = 5
UNKNOWN_KID_NEGATIVE_CACHE_SECONDS = 300

Fetcher = Callable[[str], Awaitable[Mapping[str, Any]]]
Clock = Callable[[], float]


class ClerkConfigError(Exception):
    """Required Clerk configuration is missing or unsafe. Authentication must fail closed."""


class TokenVerificationError(Exception):
    """A session token failed verification. The message is a stable reason code."""


@dataclass(frozen=True, slots=True)
class ClerkConfig:
    environment: str
    issuer: str
    jwks_url: str
    authorized_parties: tuple[str, ...]
    publishable_key: str | None


def issuer_from_publishable_key(publishable_key: str) -> str:
    """Decode the Frontend API host embedded in a Clerk publishable key."""
    if not isinstance(publishable_key, str) or not publishable_key.startswith(("pk_live_", "pk_test_")):
        raise ClerkConfigError("invalid_publishable_key")
    encoded = publishable_key.split("_", 2)[2]
    try:
        decoded = base64.b64decode(encoded + "=" * (-len(encoded) % 4), validate=True).decode("ascii")
    except (binascii.Error, ValueError, UnicodeDecodeError) as exc:
        raise ClerkConfigError("invalid_publishable_key") from exc
    if not decoded.endswith("$"):
        raise ClerkConfigError("invalid_publishable_key")
    host = decoded[:-1]
    if not host or "/" in host or " " in host:
        raise ClerkConfigError("invalid_publishable_key")
    return f"https://{host}"


def _normalize_origin(value: str, *, require_https: bool) -> str:
    parts = urlsplit(value.strip())
    if parts.scheme not in ("https", "http") or not parts.hostname or parts.path not in ("", "/") or parts.query:
        raise ClerkConfigError("invalid_authorized_party")
    if require_https and parts.scheme != "https":
        raise ClerkConfigError("authorized_party_must_be_https")
    return f"{parts.scheme}://{parts.netloc}"


def load_clerk_config(env: Mapping[str, Any]) -> ClerkConfig:
    """Build a validated ClerkConfig from Worker vars. Raises ClerkConfigError if unsafe."""
    environment = str(env.get("APP_ENV") or "production").strip().lower()
    production = environment == "production"
    publishable_key = (str(env.get("CLERK_PUBLISHABLE_KEY") or "").strip()) or None
    issuer_override = (str(env.get("CLERK_ISSUER") or "").strip().rstrip("/")) or None

    if production:
        if not publishable_key:
            raise ClerkConfigError("publishable_key_required")
        if not publishable_key.startswith("pk_live_"):
            raise ClerkConfigError("production_requires_live_publishable_key")

    derived = issuer_from_publishable_key(publishable_key) if publishable_key else None
    if production and issuer_override and issuer_override != derived:
        raise ClerkConfigError("issuer_does_not_match_publishable_key")
    issuer = issuer_override or derived
    if not issuer:
        raise ClerkConfigError("issuer_required")
    issuer_parts = urlsplit(issuer)
    if issuer_parts.scheme != "https" and (production or issuer_parts.hostname not in ("127.0.0.1", "localhost")):
        raise ClerkConfigError("issuer_must_be_https")

    raw_parties = str(env.get("CLERK_AUTHORIZED_PARTIES") or "")
    parties = tuple(
        dict.fromkeys(_normalize_origin(p, require_https=production) for p in raw_parties.split(",") if p.strip())
    )
    if not parties:
        raise ClerkConfigError("authorized_parties_required")

    return ClerkConfig(environment, issuer, f"{issuer}/.well-known/jwks.json", parties, publishable_key)


class JwksCache:
    """Per-isolate JWKS cache with bounded forced refresh on unknown kid."""

    def __init__(self, url: str, fetcher: Fetcher, *, clock: Clock = time.time, ttl: int = JWKS_TTL_SECONDS):
        self.url = url
        self._fetcher = fetcher
        self._clock = clock
        self._ttl = ttl
        self._keys: dict[str, RsaPublicKey] = {}
        self._fetched_at: float | None = None
        self._forced: list[float] = []
        self._unknown_kids: dict[str, float] = {}

    async def _refresh(self) -> None:
        try:
            document = await self._fetcher(self.url)
        except Exception as exc:  # network, HTTP or decoding failure
            raise TokenVerificationError("jwks_unavailable") from exc
        try:
            self._keys = parse_jwks(document)
        except JwksError as exc:
            raise TokenVerificationError("jwks_invalid") from exc
        self._fetched_at = self._clock()

    async def get_key(self, kid: str) -> RsaPublicKey:
        now = self._clock()
        if self._fetched_at is None or now - self._fetched_at >= self._ttl:
            try:
                await self._refresh()
            except TokenVerificationError:
                if not self._keys:
                    raise  # nothing cached: fail closed
        key = self._keys.get(kid)
        if key is not None:
            return key
        # Unknown kid: allow a bounded number of forced refreshes (key rotation).
        last_miss = self._unknown_kids.get(kid)
        self._forced = [t for t in self._forced if now - t < 60]
        if (last_miss is None or now - last_miss >= UNKNOWN_KID_NEGATIVE_CACHE_SECONDS) and len(
            self._forced
        ) < MAX_FORCED_REFRESHES_PER_MINUTE:
            self._forced.append(now)
            await self._refresh()
            key = self._keys.get(kid)
            if key is not None:
                return key
        self._unknown_kids[kid] = now
        raise TokenVerificationError("unknown_signing_key")


class ClerkSessionVerifier:
    """Implements the ClerkTokenVerifier protocol used by authenticate_request."""

    def __init__(self, config: ClerkConfig, jwks: JwksCache, *, clock: Clock = time.time):
        self.config = config
        self._jwks = jwks
        self._clock = clock

    async def verify_session_token(self, token: str, *, authorized_parties: tuple[str, ...]) -> Principal:
        try:
            decoded = decode_unverified(token)
        except JwtError as exc:
            raise TokenVerificationError("malformed_token") from exc

        header, claims = decoded.header, decoded.claims
        if header.get("alg") != "RS256":
            raise TokenVerificationError("unsupported_algorithm")
        if header.get("crit") is not None:
            raise TokenVerificationError("unsupported_critical_header")
        kid = header.get("kid")
        if not isinstance(kid, str) or not kid:
            raise TokenVerificationError("missing_kid")

        key = await self._jwks.get_key(kid)
        if not verify_rs256_signature(decoded.signing_input, decoded.signature, key):
            raise TokenVerificationError("invalid_signature")

        # Claims are trustworthy only from here on.
        if claims.get("iss") != self.config.issuer:
            raise TokenVerificationError("invalid_issuer")
        now = self._clock()
        exp, nbf = claims.get("exp"), claims.get("nbf")
        if not isinstance(exp, (int, float)) or isinstance(exp, bool) or now >= exp + CLOCK_SKEW_SECONDS:
            raise TokenVerificationError("token_expired")
        if nbf is not None and (not isinstance(nbf, (int, float)) or isinstance(nbf, bool) or now + CLOCK_SKEW_SECONDS < nbf):
            raise TokenVerificationError("token_not_yet_valid")
        allowed = tuple(p for p in authorized_parties if p in self.config.authorized_parties) or self.config.authorized_parties
        azp = claims.get("azp")
        if not isinstance(azp, str) or azp.rstrip("/") not in allowed:
            raise TokenVerificationError("invalid_authorized_party")
        sub, sid = claims.get("sub"), claims.get("sid")
        if not isinstance(sub, str) or not sub or not isinstance(sid, str) or not sid:
            raise TokenVerificationError("missing_subject_or_session")
        if claims.get("sts") not in (None, "active"):
            raise TokenVerificationError("session_not_active")

        return Principal(user_id=sub, session_id=sid, issuer=self.config.issuer, authorized_party=azp.rstrip("/"))
