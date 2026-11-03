import hmac

ALLOWED_ORIGINS = frozenset({"https://app.example.com", "https://admin.example.com"})


def validate_state_change_request(headers: dict, cookie_csrf: str, body_csrf: str) -> None:
    origin = headers.get("Origin", "")
    if origin not in ALLOWED_ORIGINS:
        raise PermissionError("Cross-origin state mutation rejected")
    if not cookie_csrf or not body_csrf:
        raise PermissionError("Missing anti-CSRF tokens")
    if not hmac.compare_digest(cookie_csrf, body_csrf):
        raise PermissionError("CSRF token mismatch")
