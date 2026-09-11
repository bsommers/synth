import asyncio


async def eval_coroutine(expr: str):
    # GOLD: CWE-094
    return eval(expr)


async def compute_expression(expr: str):
    task = asyncio.create_task(eval_coroutine(expr))
    return await task
