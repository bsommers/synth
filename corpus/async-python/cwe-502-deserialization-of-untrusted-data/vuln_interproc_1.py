"""Inter-procedural: untrusted serialized data crosses async boundaries to pickle.loads."""
import asyncio
import pickle


async def handle_session_request(request):
    # SOURCE: CWE-502
    token = request["headers"]["session"].encode()
    return await _dispatch_session(token)


async def _dispatch_session(token_bytes):
    task = asyncio.create_task(_unpack_session(token_bytes))
    return await task


async def _unpack_session(payload):
    # GOLD: CWE-502
    return pickle.loads(payload)
