"""Path-sanitized: the tainted hostname is shell-quoted before reaching the subprocess sink."""
import asyncio
import shlex


async def handle_ping_request(request):
    host = request["query"]["host"]
    return await _sanitize_and_dispatch(host)


async def _sanitize_and_dispatch(host):
    safe_host = shlex.quote(host)  # sanitizer: neutralizes shell metacharacters
    command = f"ping -c 1 {safe_host}"
    return await _exec_command(command)


async def _exec_command(cmd):
    proc = await asyncio.create_subprocess_shell(cmd)
    return await proc.wait()
