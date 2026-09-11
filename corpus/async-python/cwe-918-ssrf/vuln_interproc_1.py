"""Inter-procedural: untrusted target URL crosses coroutines to a network fetch sink."""
import asyncio
import urllib.request


async def handle_preview_request(request):
    # SOURCE: CWE-918
    target = request["query"]["url"]
    return await _dispatch_fetch(target)


async def _dispatch_fetch(target_url):
    task = asyncio.create_task(_fetch(target_url))
    return await task


async def _fetch(url):
    # GOLD: CWE-918
    return urllib.request.urlopen(url).read()
