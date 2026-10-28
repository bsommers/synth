# Inter-procedural CWE-502 Negative: Caller validates HMAC-SHA256 signature before JSON parsing
import base64
import hashlib
import hmac
import json


def load_session_token_safe(signature: str, payload_b64: str, secret_key: bytes) -> dict:
    expected_sig = hmac.new(secret_key, payload_b64.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected_sig):
        raise PermissionError("Tampered session signature")
    raw_json = base64.b64decode(payload_b64).decode("utf-8")
    return _parse_json_payload(raw_json)


def _parse_json_payload(data: str) -> dict:
    return json.loads(data)
