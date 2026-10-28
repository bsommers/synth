# Cross-file CWE-918: URL builder passes unvalidated URL to external HTTP client module
from http_client import execute_http_request


def create_partner_request(hostname: str) -> bytes:
    # SOURCE: CWE-918
    target_url = "https://" + hostname + "/v1/events"
    return execute_http_request(target_url)
