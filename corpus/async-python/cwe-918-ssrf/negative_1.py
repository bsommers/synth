import asyncio
import urllib.parse
import urllib.request

ALLOWED_HOSTS = {"images.example.com", "cdn.example.com"}


async def fetch_preview_image(user_supplied_url):
    host = urllib.parse.urlparse(user_supplied_url).hostname
    if host not in ALLOWED_HOSTS:
        raise PermissionError(f"host not in allowlist: {host}")
    return urllib.request.urlopen(user_supplied_url).read()
