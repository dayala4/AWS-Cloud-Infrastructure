
import jwt


# -------------------------------------------------------------------
# Supabase JWT Configuration
# -------------------------------------------------------------------

# Base URL of the Supabase project.
SUPABASE_URL = "https://gxakmtzvptbpyxsytpfg.supabase.co"

# Expected issuer identifies the Supabase Auth service.
SUPABASE_ISSUER = f"{SUPABASE_URL}/auth/v1"

# Public JWKS endpoint used to retrieve signing keys.
JWKS_URL = f"{SUPABASE_ISSUER}/.well-known/jwks.json"

# Restrict token verification to the ES256 signing algorithm.
JWT_ALGORITHM = "ES256"

# Expected audience for authenticated Supabase users.
JWT_AUDIENCE = "authenticated"


# -------------------------------------------------------------------
# Public Signing Key Client
# -------------------------------------------------------------------

# Retrieves public signing keys required for JWT signature verification.
jwks_client = jwt.PyJWKClient(JWKS_URL)


# -------------------------------------------------------------------
# JWT Authentication
# -------------------------------------------------------------------

def verify_supabase_token(token: str) -> dict:


    # Identify the correct public signing key using the JWT key ID (kid).
    signing_key = jwks_client.get_signing_key_from_jwt(token)

    # Validate the signature and required token claims.
    payload = jwt.decode(
        token,
        signing_key.key,
        algorithms=[JWT_ALGORITHM],
        issuer=SUPABASE_ISSUER,
        audience=JWT_AUDIENCE,
        options={
            "require": ["exp", "iss", "sub"]
        }
    )

    # Return claims only after successful verification.
    return payload