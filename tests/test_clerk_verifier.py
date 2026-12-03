"""Clerk session-token verification (Phase 1, RED first).

Covers the mandatory authentication scenarios: missing token, invalid
signature, expired, wrong issuer, wrong authorized party, malformed token,
valid user, JWKS retrieval failure and missing production configuration.
"""
import json
import time
import unittest
from pathlib import Path

from jwt_helpers import ISSUER, KID, ORIGIN, b64url, claims, jwks, make_token
from zovrena.security.auth import AuthenticationError, authenticate_request
from zovrena.security.clerk import (
    ClerkConfigError,
    ClerkSessionVerifier,
    JwksCache,
    issuer_from_publishable_key,
    load_clerk_config,
)


class FakeFetcher:
    def __init__(self, documents):
        self.documents = list(documents)
        self.calls = 0

    async def __call__(self, url):
        self.calls += 1
        doc = self.documents[min(self.calls - 1, len(self.documents) - 1)]
        if isinstance(doc, Exception):
            raise doc
        return doc


def build_verifier(fetcher=None, *, now=None, parties=(ORIGIN,)):
    fetcher = fetcher or FakeFetcher([jwks()])
    config = load_clerk_config({
        "APP_ENV": "test",
        "CLERK_ISSUER": ISSUER,
        "CLERK_AUTHORIZED_PARTIES": ",".join(parties),
    })
    clock = (lambda: now) if now is not None else time.time
    return ClerkSessionVerifier(config, JwksCache(config.jwks_url, fetcher, clock=clock), clock=clock), fetcher


class ClerkVerifierTests(unittest.IsolatedAsyncioTestCase):
    async def verify(self, token, verifier=None):
        verifier = verifier or build_verifier()[0]
        return await authenticate_request({"Authorization": f"Bearer {token}"},
                                          verifier=verifier, authorized_parties=(ORIGIN,))

    async def test_valid_token_returns_principal(self):
        principal = await self.verify(make_token())
        self.assertEqual(principal.user_id, "user_alice")
        self.assertEqual(principal.session_id, "sess_1")
        self.assertEqual(principal.issuer, ISSUER)
        self.assertEqual(principal.authorized_party, ORIGIN)

    async def test_missing_token_rejected(self):
        verifier, _ = build_verifier()
        with self.assertRaises(AuthenticationError):
            await authenticate_request({}, verifier=verifier, authorized_parties=(ORIGIN,))

    async def test_invalid_signature_rejected(self):
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(key="attacker"))

    async def test_tampered_payload_rejected(self):
        header, _, sig = make_token().split(".")
        forged = b64url(json.dumps(claims(sub="user_mallory")).encode())
        with self.assertRaises(AuthenticationError):
            await self.verify(f"{header}.{forged}.{sig}")

    async def test_expired_token_rejected(self):
        now = int(time.time())
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(claims(exp=now - 30, iat=now - 120, nbf=now - 120)))

    async def test_not_yet_valid_token_rejected(self):
        now = int(time.time())
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(claims(nbf=now + 120, exp=now + 300)))

    async def test_wrong_issuer_rejected(self):
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(claims(iss="https://evil.clerk.accounts.dev")))

    async def test_wrong_authorized_party_rejected(self):
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(claims(azp="https://evil.example")))

    async def test_missing_authorized_party_rejected(self):
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(claims(azp=None)))

    async def test_missing_subject_or_session_rejected(self):
        for missing in ("sub", "sid"):
            with self.subTest(missing=missing), self.assertRaises(AuthenticationError):
                await self.verify(make_token(claims(**{missing: None})))

    async def test_pending_session_rejected(self):
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(claims(sts="pending")))

    async def test_malformed_tokens_rejected(self):
        for token in ("abc", "a.b", "a.b.c.d", "!!!.###.$$$", make_token().replace(".", "..", 1)):
            with self.subTest(token=token), self.assertRaises(AuthenticationError):
                await self.verify(token)

    async def test_algorithm_confusion_rejected(self):
        for alg in ("none", "HS256", "RS512"):
            with self.subTest(alg=alg), self.assertRaises(AuthenticationError):
                await self.verify(make_token(alg=alg))

    async def test_unknown_kid_rejected_after_single_refresh(self):
        verifier, fetcher = build_verifier(FakeFetcher([jwks(), jwks()]))
        await self.verify(make_token(), verifier)  # warms cache
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(kid="rotated-unknown"), verifier)
        self.assertEqual(fetcher.calls, 2)

    async def test_key_rotation_picked_up(self):
        verifier, fetcher = build_verifier(FakeFetcher([jwks(), jwks(kid="new-kid")]))
        await self.verify(make_token(), verifier)
        principal = await self.verify(make_token(kid="new-kid"), verifier)
        self.assertEqual(principal.user_id, "user_alice")

    async def test_jwks_cached_between_requests(self):
        verifier, fetcher = build_verifier()
        for _ in range(3):
            await self.verify(make_token(), verifier)
        self.assertEqual(fetcher.calls, 1)

    async def test_jwks_retrieval_failure_fails_closed(self):
        verifier, _ = build_verifier(FakeFetcher([RuntimeError("network down")]))
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(), verifier)

    async def test_jwks_invalid_document_fails_closed(self):
        verifier, _ = build_verifier(FakeFetcher([{"keys": [{"kty": "EC", "kid": KID}]}]))
        with self.assertRaises(AuthenticationError):
            await self.verify(make_token(), verifier)


class ClerkConfigTests(unittest.TestCase):
    def test_issuer_derived_from_publishable_key(self):
        # Real production publishable key (public by design) for clerk.zovrena.biz.id.
        self.assertEqual(issuer_from_publishable_key("pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk"),
                         "https://clerk.zovrena.biz.id")

    def test_missing_configuration_fails_closed(self):
        with self.assertRaises(ClerkConfigError):
            load_clerk_config({})
        with self.assertRaises(ClerkConfigError):
            load_clerk_config({"CLERK_PUBLISHABLE_KEY": "pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk"})  # no parties

    def test_production_requires_live_key(self):
        with self.assertRaises(ClerkConfigError):
            load_clerk_config({"APP_ENV": "production",
                               "CLERK_PUBLISHABLE_KEY": "pk_test_Y2xlcmsuem92cmVuYS5iaXouaWQk",
                               "CLERK_AUTHORIZED_PARTIES": ORIGIN})

    def test_production_rejects_issuer_override_mismatch(self):
        with self.assertRaises(ClerkConfigError):
            load_clerk_config({"APP_ENV": "production",
                               "CLERK_PUBLISHABLE_KEY": "pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk",
                               "CLERK_ISSUER": "https://evil.example",
                               "CLERK_AUTHORIZED_PARTIES": ORIGIN})

    def test_production_rejects_plain_http_parties(self):
        with self.assertRaises(ClerkConfigError):
            load_clerk_config({"APP_ENV": "production",
                               "CLERK_PUBLISHABLE_KEY": "pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk",
                               "CLERK_AUTHORIZED_PARTIES": "http://app.zovrena.biz.id"})

    def test_valid_production_configuration(self):
        config = load_clerk_config({"APP_ENV": "production",
                                    "CLERK_PUBLISHABLE_KEY": "pk_live_Y2xlcmsuem92cmVuYS5iaXouaWQk",
                                    "CLERK_AUTHORIZED_PARTIES": "https://app.zovrena.biz.id, https://zovrena.biz.id"})
        self.assertEqual(config.issuer, "https://clerk.zovrena.biz.id")
        self.assertEqual(config.jwks_url, "https://clerk.zovrena.biz.id/.well-known/jwks.json")
        self.assertEqual(config.authorized_parties, ("https://app.zovrena.biz.id", "https://zovrena.biz.id"))

    def test_real_production_jwks_fixture_is_parseable(self):
        from zovrena.security.jwt_rs256 import parse_jwks
        doc = json.loads((Path(__file__).parent / "fixtures" / "clerk_production_jwks.json").read_text())
        keys = parse_jwks(doc)
        self.assertIn("ins_3MvZZrcZeclP3b8qaDa2NWtdgp8", keys)


if __name__ == "__main__":
    unittest.main()
