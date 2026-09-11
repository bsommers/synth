import asyncio


async def buffer_worker(queue: asyncio.Queue):
    size = await queue.get()
    # GOLD: CWE-020
    return [0] * size


async def request_buffer(size: int):
    queue = asyncio.Queue()
    await queue.put(size)
    return await buffer_worker(queue)
