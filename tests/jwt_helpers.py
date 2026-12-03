"""Test-only helpers to mint RS256 JWTs with locally generated keys.

These keys (tests/fixtures/test_rsa_keys.json) are never trusted by any
deployed environment; they exist only to exercise the verifier.
"""
from __future__ import annotations

import base64
import hashlib
import json
import time
from pathlib import Path

_KEYS = json.loads((Path(__file__).parent / "fixtures" / "test_rsa_keys.json").read_text())["keys"]
_SHA256_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")

ISSUER = "https://clerk.test.zovrena.invalid"
ORIGIN = "https://app.zovrena.biz.id"
KID = "test-kid-primary"


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _int_to_b64url(value: int) -> str:
    return b64url(value.to_bytes((value.bit_length() + 7) // 8, "big"))


def jwks(name: str = "primary", kid: str = KID) -> dict:
    key = _KEYS[name]
    return {"keys": [{"kty": "RSA", "use": "sig", "alg": "RS256", "kid": kid,
                      "n": _int_to_b64url(key["n"]), "e": _int_to_b64url(key["e"])}]}


def sign(payload: bytes, name: str = "primary") -> bytes:
    key = _KEYS[name]
    k = (key["n"].bit_length() + 7) // 8
    digest_info = _SHA256_PREFIX + hashlib.sha256(payload).digest()
    em = b"\x00\x01" + b"\xff" * (k - len(digest_info) - 3) + b"\x00" + digest_info
    return pow(int.from_bytes(em, "big"), key["d"], key["n"]).to_bytes(k, "big")


def claims(**overrides) -> dict:
    now = int(time.time())
    base = {"iss": ISSUER, "sub": "user_alice", "sid": "sess_1", "azp": ORIGIN,
            "iat": now, "nbf": now - 5, "exp": now + 60}
    base.update(overrides)
    return {k: v for k, v in base.items() if v is not None}


def make_token(claim_set: dict | None = None, *, key: str = "primary", kid: str = KID,
               alg: str = "RS256", header_extra: dict | None = None) -> str:
    header = {"alg": alg, "typ": "JWT", "kid": kid, **(header_extra or {})}
    signing_input = f"{b64url(json.dumps(header).encode())}.{b64url(json.dumps(claim_set or claims()).encode())}"
    return f"{signing_input}.{b64url(sign(signing_input.encode(), key))}"
