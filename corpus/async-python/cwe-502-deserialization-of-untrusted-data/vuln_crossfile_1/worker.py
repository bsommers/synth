"""Asynchronous worker module. Deserializes incoming session data."""
import asyncio
import pickle


async def parse_session_payload(payload):
    # GOLD: CWE-502
    return pickle.loads(payload)
