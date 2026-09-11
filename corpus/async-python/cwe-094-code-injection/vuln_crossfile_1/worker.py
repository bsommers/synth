"""Asynchronous worker module. Evaluates incoming code expression."""
import asyncio


async def evaluate_code(expression):
    # GOLD: CWE-094
    return eval(expression)
