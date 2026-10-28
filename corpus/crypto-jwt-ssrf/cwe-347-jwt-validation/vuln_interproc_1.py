# Inter-procedural CWE-347: Caller passes verification-disabled options to helper decoder
import jwt


def authenticate_request(token: str) -> dict:
    # SOURCE: CWE-347
    decode_options = {"verify_signature": False}
    return _parse_payload(token, decode_options)


def _parse_payload(raw_token: str, options: dict) -> dict:
    # GOLD: CWE-347
    return jwt.decode(raw_token, options=options)
