import asyncio
import pickle


async def restore_session(payload: bytes):
    # GOLD: CWE-502
    return pickle.loads(payload)
