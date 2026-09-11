# Safe JWT Verification: Enforces strict HS256 algorithm and expiration validation
import jwt

SECRET_KEY = "server_jwt_secret_token"

def parse_user_session_safe(token: str) -> dict:
    # Strictly requires HS256 algorithm and checks expiration claims
    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=["HS256"],
        options={"require": ["exp", "iat"], "verify_signature": True},
    )
