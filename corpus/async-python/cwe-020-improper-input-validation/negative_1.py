import asyncio

MAX_BUFFER = 1 << 20


async def allocate_memory(requested_size: int):
    if requested_size < 0 or requested_size > MAX_BUFFER:
        raise ValueError("requested_size out of bounds")
    return [0] * requested_size
