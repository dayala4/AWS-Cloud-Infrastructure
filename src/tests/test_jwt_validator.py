import time
import jwt

from types import SimpleNamespace

from src.security.jwt_validator import (
    jwks_client,
    verify_supabase_token
)

from cryptography.hazmat.primitives.asymmetric import ec


def create_test_token():
    """Generate a locally signed JWT for authentication testing."""

    # Generate a temporary P-256 private key for ES256 signing.
    private_key = ec.generate_private_key(ec.SECP256R1())

    # Build a test token with the claims expected from Supabase Auth.
    payload = {
        "sub": "test-user-123",
        "iss": "https://gxakmtzvptbpyxsytpfg.supabase.co/auth/v1",
        "aud": "authenticated",
        "exp": int(time.time()) + 3600
    }

    # Sign the token using a test key ID.
    token = jwt.encode(
        payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    return token, private_key

def test_verify_valid_supabase_token(monkeypatch):
    """Verify that a correctly signed JWT is accepted."""

    # Generate a test token and its matching private key.
    token, private_key = create_test_token()

    # Retrieve the public key used for signature verification.
    public_key = private_key.public_key()

    # Replace the live JWKS lookup with the local test key.
    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=public_key)
    )

    # Verify the token and retrieve its claims.
    payload = verify_supabase_token(token)

    # Confirm that the verified identity matches the test user.
    assert payload["sub"] == "test-user-123"
    assert payload["aud"] == "authenticated"

def test_reject_expired_token(monkeypatch):
    """Reject a JWT that has expired."""

    token, private_key = create_test_token()

    public_key = private_key.public_key()

    # Replace JWKS lookup with the local test key.
    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=public_key)
    )

    # Change the expiration claim to a time in the past.
    expired_payload = jwt.decode(
        token,
        options={"verify_signature": False}
    )
    expired_payload["exp"] = int(time.time()) - 3600

    expired_token = jwt.encode(
        expired_payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    # Confirm that verification rejects the expired token.
    try:
        verify_supabase_token(expired_token)
        assert False, "Expired token should have been rejected"
    except jwt.ExpiredSignatureError:
        pass

def test_reject_invalid_signature(monkeypatch):
    """Reject a JWT signed with an unauthorized key."""

    token, private_key = create_test_token()

    # Generate a different key for verification.
    unauthorized_key = ec.generate_private_key(ec.SECP256R1())

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=unauthorized_key.public_key())
    )

    # Confirm that verification rejects the invalid signature.
    try:
        verify_supabase_token(token)
        assert False, "Invalid signature should have been rejected"
    except jwt.InvalidSignatureError:
        pass

def test_reject_wrong_issuer(monkeypatch):
    """Reject a JWT with an unexpected issuer."""

    token, private_key = create_test_token()
    public_key = private_key.public_key()

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=public_key)
    )

    payload = jwt.decode(
        token,
        options={"verify_signature": False}
    )
    payload["iss"] = "https://unauthorized.example.com"

    invalid_token = jwt.encode(
        payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    try:
        verify_supabase_token(invalid_token)
        assert False, "Wrong issuer should have been rejected"
    except jwt.InvalidIssuerError:
        pass

def test_reject_wrong_audience(monkeypatch):
    """Reject a JWT with an unexpected audience."""

    token, private_key = create_test_token()
    public_key = private_key.public_key()

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=public_key)
    )

    payload = jwt.decode(
        token,
        options={"verify_signature": False}
    )
    payload["aud"] = "unauthorized-application"

    invalid_token = jwt.encode(
        payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    try:
        verify_supabase_token(invalid_token)
        assert False, "Wrong audience should have been rejected"
    except jwt.InvalidAudienceError:
        pass

def test_reject_missing_subject(monkeypatch):
    """Reject a JWT without a subject claim."""

    token, private_key = create_test_token()
    public_key = private_key.public_key()

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=public_key)
    )

    payload = jwt.decode(
        token,
        options={"verify_signature": False}
    )
    del payload["sub"]

    invalid_token = jwt.encode(
        payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    try:
        verify_supabase_token(invalid_token)
        assert False, "Missing subject should have been rejected"
    except jwt.MissingRequiredClaimError:
        pass