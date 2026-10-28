# Safe inter-procedural JWT verification: Caller configures strict verification options
import jwt

SECRET_KEY = "server_jwt_secret_token"


def authenticate_request(token: str) -> dict:
    decode_options = {"verify_signature": True, "require": ["exp", "iat"]}
    return _parse_payload(token, decode_options)


def _parse_payload(raw_token: str, options: dict) -> dict:
    return jwt.decode(raw_token, SECRET_KEY, algorithms=["HS256"], options=options)
