import asyncio


async def run_check(host):
    # GOLD: CWE-078
    proc = await asyncio.create_subprocess_shell(f"nslookup {host}")
    return await proc.wait()


async def check_hosts(host1, host2):
    return await asyncio.gather(
        run_check(host1),
        run_check(host2),
    )
