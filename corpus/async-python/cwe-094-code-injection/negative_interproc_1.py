"""Path-sanitized: expression is validated against an arithmetic grammar before the eval sink."""
import asyncio
import re

_ARITHMETIC_ONLY = re.compile(r"^[0-9+\-*/() .]+$")


async def handle_compute_request(request):
    code_str = request["query"]["calc"]
    return await _validate_and_compute(code_str)


async def _validate_and_compute(expression):
    if not _ARITHMETIC_ONLY.match(expression):  # sanitizer: rejects identifiers and calls
        raise ValueError("only arithmetic expressions are permitted")
    return await _run_code(expression)


async def _run_code(code_str):
    return eval(code_str)
