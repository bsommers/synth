"""Asynchronous session handler. Forwards raw session cookie to worker."""
import asyncio
from worker import parse_session_payload


async def handle_request(request):
    # SOURCE: CWE-502
    data = request["cookies"]["session"].encode()
    return await parse_session_payload(data)
