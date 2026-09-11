import asyncio


async def allocate_memory(requested_size: int):
    # GOLD: CWE-020
    return [0] * requested_size
