# Safe cross-file outbound request: Hostname validated against strict allowlist
from http_client import execute_http_request

ALLOWED_HOSTS = {"api.example.com", "hooks.example.com"}


def create_partner_request(hostname: str) -> bytes:
    if hostname not in ALLOWED_HOSTS:
        raise ValueError("Host not permitted")
    target_url = "https://" + hostname + "/v1/events"
    return execute_http_request(target_url)
