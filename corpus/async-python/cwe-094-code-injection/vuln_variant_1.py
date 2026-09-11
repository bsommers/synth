import asyncio


async def execute_dynamic_code(code_str: str):
    # GOLD: CWE-094
    return eval(code_str)
