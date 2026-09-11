"""Inter-procedural: unvalidated size passes through coroutine calls before allocation."""
import asyncio


async def handle_alloc_request(request):
    # SOURCE: CWE-020
    requested = int(request["query"]["size"])
    return await _dispatch_alloc(requested)


async def _dispatch_alloc(size):
    task = asyncio.create_task(_create_buffer(size))
    return await task


async def _create_buffer(size):
    # GOLD: CWE-020
    return [0] * size
