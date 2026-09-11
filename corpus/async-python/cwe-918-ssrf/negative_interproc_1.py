"""Path-sanitized: target URL hostname is checked against an allowlist before the fetch sink."""
import asyncio
import urllib.parse
import urllib.request

ALLOWED_HOSTS = frozenset({"images.example.com", "cdn.example.com"})


async def handle_preview_request(request):
    target = request["query"]["url"]
    return await _check_and_fetch(target)


async def _check_and_fetch(target_url):
    host = urllib.parse.urlparse(target_url).hostname
    if host not in ALLOWED_HOSTS:  # sanitizer: rejects unauthorized target hosts
        raise ValueError("host not permitted")
    return await _fetch(target_url)


async def _fetch(url):
    return urllib.request.urlopen(url).read()
