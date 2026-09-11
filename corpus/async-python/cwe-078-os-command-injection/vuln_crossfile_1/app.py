"""Asynchronous request handler module. Forwards untrusted command payload to worker."""
import asyncio
from worker import run_shell_command


async def handle_command_request(request):
    # SOURCE: CWE-078
    target = request["query"]["target"]
    command = f"nslookup {target}"
    return await run_shell_command(command)
