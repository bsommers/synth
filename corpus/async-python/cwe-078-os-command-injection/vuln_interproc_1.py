"""Inter-procedural: tainted hostname crosses async task boundaries to a shell sink."""
import asyncio


async def handle_ping_request(request):
    # SOURCE: CWE-078
    host = request["query"]["host"]
    command = f"ping -c 1 {host}"
    return await _dispatch_command(command)


async def _dispatch_command(cmd):
    task = asyncio.create_task(_exec_command(cmd))
    return await task


async def _exec_command(cmd):
    # GOLD: CWE-078
    proc = await asyncio.create_subprocess_shell(cmd)
    return await proc.wait()
