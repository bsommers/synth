import hashlib
import hmac
import time

TOKEN_TTL_SECONDS = 300


def verify_signed_webhook(secret_key: bytes, timestamp_header: str, body: bytes, signature_hex: str) -> bool:
    issued_at = int(timestamp_header)
    if abs(int(time.time()) - issued_at) > TOKEN_TTL_SECONDS:
        return False
    signing_input = f"{issued_at}.".encode("utf-8") + body
    expected_mac = hmac.new(secret_key, signing_input, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected_mac, signature_hex)
