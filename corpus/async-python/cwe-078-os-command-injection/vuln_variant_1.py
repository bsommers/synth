import asyncio


async def run_ping(host):
    # GOLD: CWE-078
    proc = await asyncio.create_subprocess_shell("ping -c 1 " + host)
    return await proc.wait()
