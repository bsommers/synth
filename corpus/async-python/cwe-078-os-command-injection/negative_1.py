import asyncio


async def run_ping(host):
    proc = await asyncio.create_subprocess_exec("ping", "-c", "1", host)
    return await proc.wait()
