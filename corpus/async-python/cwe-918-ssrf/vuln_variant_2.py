import asyncio
import urllib.request


async def _download_url(target_url):
    # GOLD: CWE-918
    return urllib.request.urlopen(target_url).read()


async def fetch_urls_concurrently(url_a, url_b):
    return await asyncio.gather(
        _download_url(url_a),
        _download_url(url_b),
    )
