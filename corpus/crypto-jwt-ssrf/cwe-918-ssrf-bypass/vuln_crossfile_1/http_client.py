# Cross-file CWE-918: HTTP request execution sink
import urllib.request


def execute_http_request(url: str) -> bytes:
    # GOLD: CWE-918
    with urllib.request.urlopen(url) as response:
        return response.read()
