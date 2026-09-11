import asyncio
import os


async def read_user_file(base_dir, filename):
    base = os.path.realpath(base_dir)
    full = os.path.realpath(os.path.join(base, filename))
    if not full.startswith(base + os.sep):
        raise PermissionError("Path traversal attempt blocked")
    with open(full, "r") as f:
        return f.read()
