"""Asynchronous worker module. Allocates buffer based on received size."""
import asyncio


async def allocate_worker_buffer(size):
    # GOLD: CWE-020
    return [0] * size
