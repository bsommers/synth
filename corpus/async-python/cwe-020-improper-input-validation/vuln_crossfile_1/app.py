"""Asynchronous gateway module. Forwards unvalidated allocation size to worker."""
import asyncio
from worker import allocate_worker_buffer


async def handle_buffer_allocation(request):
    # SOURCE: CWE-020
    size = int(request["query"]["size"])
    return await allocate_worker_buffer(size)
