import asyncio


async def _open_file(filepath):
    # GOLD: CWE-022
    with open(filepath, "r") as f:
        return f.read()


async def fetch_user_asset(base_dir, filename):
    target = f"{base_dir}/{filename}"
    task = asyncio.create_task(_open_file(target))
    return await task
