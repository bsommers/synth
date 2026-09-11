"""Inter-procedural: untrusted code string flows across async coroutines to an eval sink."""
import asyncio


async def handle_compute_request(request):
    # SOURCE: CWE-094
    code_str = request["query"]["calc"]
    return await _dispatch_calculation(code_str)


async def _dispatch_calculation(code_str):
    task = asyncio.create_task(_run_code(code_str))
    return await task


async def _run_code(code_str):
    # GOLD: CWE-094
    return eval(code_str)
