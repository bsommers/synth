# CWE-347: Acceptance of "none" Algorithm in JWT Signature Verification
import jwt

SECRET_KEY = "server_jwt_secret_token"

def parse_user_session(token: str) -> dict:
    # Vulnerable: Allows unsigned "none" algorithm tokens
    # GOLD: CWE-347
    return jwt.decode(token, SECRET_KEY, algorithms=["none", "HS256"])
