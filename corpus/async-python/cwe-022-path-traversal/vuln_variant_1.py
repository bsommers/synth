import asyncio


async def read_user_file(base_dir, filename):
    path = f"{base_dir}/{filename}"
    # GOLD: CWE-022
    with open(path, "r") as f:
        return f.read()
