# Safe JWT Verification: RS256 asymmetric public key verification with strict audience and issuer validation
import jwt

PUBLIC_KEY = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAz1234567890abcdef
-----END PUBLIC KEY-----"""


def verify_partner_token_safe(token: str) -> dict:
    return jwt.decode(
        token,
        PUBLIC_KEY,
        algorithms=["RS256"],
        audience="https://api.example.com",
        issuer="https://auth.example.com",
        options={"require": ["exp", "iss", "aud"], "verify_signature": True},
    )
