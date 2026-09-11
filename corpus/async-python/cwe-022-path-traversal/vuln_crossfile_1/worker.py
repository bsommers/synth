"""Asynchronous worker module. Reads the requested file from disk."""
import asyncio


async def read_file_contents(path):
    # GOLD: CWE-022
    with open(path, "r") as f:
        return f.read()
