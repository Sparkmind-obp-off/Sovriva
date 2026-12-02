import unittest

from zovrena.security.auth import (
    AuthenticationError,
    Principal,
    authenticate_request,
    extract_session_token,
)


class FakeVerifier:
    async def verify_session_token(self, token, *, authorized_parties):
        if token != "valid-test-token":
            raise ValueError("invalid")
        return Principal("user_test", "sess_test", "https://test.clerk.accounts.dev", authorized_parties[0])


class AuthBoundaryTests(unittest.IsolatedAsyncioTestCase):
    def test_extract_bearer_token(self):
        self.assertEqual(extract_session_token({"Authorization": "Bearer abc"}), "abc")

    def test_extract_session_cookie(self):
        self.assertEqual(extract_session_token({"Cookie": "other=x; __session=abc; theme=dark"}), "abc")

    async def test_missing_token_fails_closed(self):
        with self.assertRaises(AuthenticationError):
            await authenticate_request({}, verifier=FakeVerifier(), authorized_parties=("https://app.example",))

    async def test_missing_allowed_origins_fails_closed(self):
        with self.assertRaises(AuthenticationError):
            await authenticate_request({"Authorization": "Bearer valid-test-token"}, verifier=FakeVerifier(), authorized_parties=())

    async def test_verified_principal_is_returned(self):
        principal = await authenticate_request(
            {"Authorization": "Bearer valid-test-token"},
            verifier=FakeVerifier(),
            authorized_parties=("https://app.example",),
        )
        self.assertEqual(principal.user_id, "user_test")


if __name__ == "__main__":
    unittest.main()
