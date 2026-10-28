# Safe cross-file outbound request: HTTP request execution
import urllib.request


def execute_http_request(url: str) -> bytes:
    with urllib.request.urlopen(url) as response:
        return response.read()
