"""Minimal, dependency-free RS256 JWT verification.

Why pure Python: Cloudflare Python Workers run on Pyodide, where native
crypto wheels are not guaranteed. RSASSA-PKCS1-v1_5 verification with SHA-256
only needs big-integer modular exponentiation and hashlib, both available in
CPython and Pyodide. Only *verification* with public keys is implemented;
no private-key material is ever handled here.

Security properties:
- Only alg == "RS256" is accepted (no "none", no HMAC, no alg switching).
- The full PKCS#1 v1.5 encoded message is rebuilt and compared in constant
  time (no lenient ASN.1 parsing -> no Bleichenbacher-style forgery).
- Keys shorter than 2048 bits are rejected.
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import json
from dataclasses import dataclass
from typing import Any, Mapping

_SHA256_DIGEST_INFO_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")
MIN_KEY_BITS = 2048
MAX_TOKEN_LENGTH = 8192


class JwtError(Exception):
    """Token is malformed or its signature/format is invalid."""


class JwksError(Exception):
    """A JWKS document is invalid or contains no usable signing keys."""


@dataclass(frozen=True, slots=True)
class RsaPublicKey:
    kid: str
    n: int
    e: int

    @property
    def size_bytes(self) -> int:
        return (self.n.bit_length() + 7) // 8


@dataclass(frozen=True, slots=True)
class DecodedJwt:
    header: dict[str, Any]
    claims: dict[str, Any]
    signing_input: bytes
    signature: bytes


def b64url_decode(segment: str) -> bytes:
    if not isinstance(segment, str) or not segment:
        raise JwtError("empty_segment")
    if any(ch not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_" for ch in segment):
        raise JwtError("invalid_base64url")
    try:
        return base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4))
    except (binascii.Error, ValueError) as exc:
        raise JwtError("invalid_base64url") from exc


def _json_object(raw: bytes, label: str) -> dict[str, Any]:
    try:
        value = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise JwtError(f"invalid_{label}_json") from exc
    if not isinstance(value, dict):
        raise JwtError(f"invalid_{label}_json")
    return value


def decode_unverified(token: str) -> DecodedJwt:
    """Split and parse a compact JWS. The result MUST NOT be trusted until verified."""
    if not isinstance(token, str) or len(token) > MAX_TOKEN_LENGTH:
        raise JwtError("invalid_token")
    parts = token.split(".")
    if len(parts) != 3:
        raise JwtError("invalid_token_structure")
    header = _json_object(b64url_decode(parts[0]), "header")
    claims = _json_object(b64url_decode(parts[1]), "claims")
    signature = b64url_decode(parts[2])
    return DecodedJwt(header, claims, f"{parts[0]}.{parts[1]}".encode("ascii"), signature)


def verify_rs256_signature(signing_input: bytes, signature: bytes, key: RsaPublicKey) -> bool:
    k = key.size_bytes
    if len(signature) != k:
        return False
    s = int.from_bytes(signature, "big")
    if s >= key.n:
        return False
    em = pow(s, key.e, key.n).to_bytes(k, "big")
    digest_info = _SHA256_DIGEST_INFO_PREFIX + hashlib.sha256(signing_input).digest()
    padding_len = k - len(digest_info) - 3
    if padding_len < 8:
        return False
    expected = b"\x00\x01" + b"\xff" * padding_len + b"\x00" + digest_info
    return hmac.compare_digest(em, expected)


def _b64url_uint(value: Any, label: str) -> int:
    if not isinstance(value, str):
        raise JwksError(f"invalid_{label}")
    try:
        raw = b64url_decode(value)
    except JwtError as exc:
        raise JwksError(f"invalid_{label}") from exc
    return int.from_bytes(raw, "big")


def parse_jwks(document: Mapping[str, Any]) -> dict[str, RsaPublicKey]:
    """Return usable RS256 signing keys by kid. Raises JwksError if none are usable."""
    if not isinstance(document, Mapping) or not isinstance(document.get("keys"), list):
        raise JwksError("invalid_jwks_document")
    keys: dict[str, RsaPublicKey] = {}
    for entry in document["keys"]:
        if not isinstance(entry, Mapping):
            continue
        if entry.get("kty") != "RSA" or entry.get("use", "sig") != "sig" or entry.get("alg", "RS256") != "RS256":
            continue
        kid = entry.get("kid")
        if not isinstance(kid, str) or not kid:
            continue
        try:
            n = _b64url_uint(entry.get("n"), "modulus")
            e = _b64url_uint(entry.get("e"), "exponent")
        except JwksError:
            continue
        if n.bit_length() < MIN_KEY_BITS or e < 3 or e % 2 == 0:
            continue
        keys[kid] = RsaPublicKey(kid=kid, n=n, e=e)
    if not keys:
        raise JwksError("no_usable_signing_keys")
    return keys
