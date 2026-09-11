"""Inter-procedural: untrusted file path crosses coroutine boundaries to a file read sink."""
import asyncio


async def handle_file_request(base_dir, request):
    # SOURCE: CWE-022
    filename = request["query"]["file"]
    path = f"{base_dir}/{filename}"
    return await _dispatch_file_read(path)


async def _dispatch_file_read(path):
    task = asyncio.create_task(_read_file(path))
    return await task


async def _read_file(filepath):
    # GOLD: CWE-022
    with open(filepath, "r") as f:
        return f.read()
