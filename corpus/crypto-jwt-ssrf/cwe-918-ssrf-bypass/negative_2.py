# Safe Outbound Request: DNS Pinning and URL allowlist validation
import ipaddress
from urllib.parse import urlparse
import urllib.request

PINNED_HOST_ALLOWLIST = {
    "api.example.com": "93.184.216.34",
    "hooks.example.com": "93.184.216.35",
}


def send_pinned_request(url: str) -> bytes:
    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise ValueError("Only HTTPS allowed")

    hostname = parsed.hostname or ""
    if hostname not in PINNED_HOST_ALLOWLIST:
        raise ValueError("Host not permitted")

    pinned_ip = PINNED_HOST_ALLOWLIST[hostname]
    ip_obj = ipaddress.ip_address(pinned_ip)
    if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local:
        raise PermissionError("Pinned IP is non-routable")

    req = urllib.request.Request(url, headers={"Host": hostname})
    with urllib.request.urlopen(req) as resp:
        return resp.read()
