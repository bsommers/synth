import urllib.parse
import urllib.request

ALLOWED_API_HOSTS = frozenset({"api.example.com", "partners.example.org"})


def fetch_partner_status(raw_endpoint_url: str) -> bytes:
    parsed = urllib.parse.urlsplit(raw_endpoint_url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_API_HOSTS:
        raise PermissionError("Blocked outbound request to untrusted host")
    if parsed.port not in (None, 443):
        raise PermissionError("Blocked non-standard outbound port")
    safe_url = urllib.parse.urlunsplit(("https", parsed.hostname, parsed.path, parsed.query, ""))
    with urllib.request.urlopen(safe_url, timeout=5) as resp:
        return resp.read()
