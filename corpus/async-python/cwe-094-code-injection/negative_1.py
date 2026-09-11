import ast
import asyncio


async def execute_dynamic_code(code_str: str):
    return ast.literal_eval(code_str)
