import asyncio
import json


async def restore_session(payload: str):
    return json.loads(payload)
