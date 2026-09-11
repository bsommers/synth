"""Asynchronous webhook gateway. Forwards destination URL to worker."""
import asyncio
from worker import fetch_remote_url


async def handle_webhook(request):
    # SOURCE: CWE-918
    dest_url = request["query"]["callback"]
    return await fetch_remote_url(dest_url)
