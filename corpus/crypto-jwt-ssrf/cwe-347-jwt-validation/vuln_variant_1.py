# CWE-347: Improper Verification of Cryptographic Signature (Unverified JWT Decode)
import jwt

def get_token_claims(raw_token: str) -> dict:
    # Vulnerable: Signature verification explicitly disabled
    # GOLD: CWE-347
    return jwt.decode(raw_token, options={"verify_signature": False})
