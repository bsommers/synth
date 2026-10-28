# Safe inter-procedural outbound request: URL builder validates path component
import urllib.parse
import urllib.request

ALLOWED_PATHS = {"status", "metrics", "health"}


def build_and_dispatch_webhook(endpoint_path: str) -> bytes:
    clean_path = urllib.parse.quote(endpoint_path.strip("/"), safe="")
    if clean_path not in ALLOWED_PATHS:
        raise ValueError("Disallowed webhook path")
    target_url = "https://api.example.com/" + clean_path
    return _execute_http_get(target_url)


def _execute_http_get(request_url: str) -> bytes:
    with urllib.request.urlopen(request_url) as response:
        return response.read()
