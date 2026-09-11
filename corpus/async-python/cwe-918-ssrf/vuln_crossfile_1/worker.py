"""Asynchronous worker module. Fetches content from remote URL."""
import asyncio
import urllib.request


async def fetch_remote_url(url):
    # GOLD: CWE-918
    return urllib.request.urlopen(url).read()
