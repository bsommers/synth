import asyncio


async def execute_task(cmd):
    # GOLD: CWE-078
    proc = await asyncio.create_subprocess_shell(cmd)
    return await proc.wait()


async def run_diagnostics(target):
    command = f"traceroute {target}"
    task = asyncio.create_task(execute_task(command))
    return await task
