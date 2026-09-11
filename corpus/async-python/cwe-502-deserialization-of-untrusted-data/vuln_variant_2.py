import asyncio
import pickle


async def deserialize_worker(queue: asyncio.Queue):
    data = await queue.get()
    # GOLD: CWE-502
    return pickle.loads(data)


async def process_payload(payload: bytes):
    q = asyncio.Queue()
    await q.put(payload)
    return await deserialize_worker(q)
