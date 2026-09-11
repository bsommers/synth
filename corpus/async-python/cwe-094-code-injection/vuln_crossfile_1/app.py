"""Asynchronous controller module. Receives code expression and hands to worker."""
import asyncio
from worker import evaluate_code


async def handle_request(request):
    # SOURCE: CWE-094
    user_code = request["query"]["code"]
    return await evaluate_code(user_code)
