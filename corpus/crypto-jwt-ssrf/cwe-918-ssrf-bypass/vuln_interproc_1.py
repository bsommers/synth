# Inter-procedural CWE-918: URL builder passes constructed URL to HTTP client sink
import urllib.request


def build_and_dispatch_webhook(endpoint_path: str) -> bytes:
    # SOURCE: CWE-918
    target_url = "https://api.example.com/" + endpoint_path
    return _execute_http_get(target_url)


def _execute_http_get(request_url: str) -> bytes:
    # GOLD: CWE-918
    with urllib.request.urlopen(request_url) as response:
        return response.read()
