# Safe Outbound Request: Strict Domain Whitelist & Private IP Resolution Check
import ipaddress
import socket
from urllib.parse import urlparse
import urllib.request

ALLOWED_HOSTS = {"api.example.com", "hooks.example.com"}

def fetch_webhook_safe(raw_url: str) -> bytes:
    parsed = urlparse(raw_url)
    if parsed.scheme not in ("https",):
        raise ValueError("Only HTTPS allowed")
    
    hostname = parsed.hostname or ""
    if hostname not in ALLOWED_HOSTS:
        raise ValueError("Host not in strict allowlist")

    # Resolve IP and verify not private / loopback / link-local
    resolved_ip = socket.gethostbyname(hostname)
    ip_obj = ipaddress.ip_address(resolved_ip)
    if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local:
        raise PermissionError("Resolved to non-routable private IP")

    with urllib.request.urlopen(raw_url) as res:
        return res.read()
