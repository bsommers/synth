# CWE-918: Server-Side Request Forgery targeting Cloud Metadata via Decimal IP Encoding
import urllib.request
from urllib.parse import urlparse

def fetch_webhook_url(raw_url: str) -> bytes:
    parsed = urlparse(raw_url)
    # Naive check blocks literal string '169.254.169.254' but fails against decimal '2852039166'
    if "169.254.169.254" in parsed.netloc or "localhost" in parsed.netloc:
        raise PermissionError("Internal metadata endpoint blocked")
    
    # GOLD: CWE-918
    with urllib.request.urlopen(raw_url) as res:
        return res.read()
