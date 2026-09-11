"""Asynchronous worker module. Executes the shell command."""
import asyncio


async def run_shell_command(command):
    # GOLD: CWE-078
    proc = await asyncio.create_subprocess_shell(command)
    return await proc.wait()
