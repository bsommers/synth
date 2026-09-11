"""Path-sanitized: requested size is bounds-checked before reaching the allocation sink."""
import asyncio

MAX_BUFFER = 1 << 20


async def handle_alloc_request(request):
    requested = int(request["query"]["size"])
    return await _check_and_dispatch(requested)


async def _check_and_dispatch(size):
    if not 0 < size <= MAX_BUFFER:  # sanitizer: bounds untrusted allocation size
        raise ValueError("Allocation size out of allowed bounds")
    return await _create_buffer(size)


async def _create_buffer(size):
    return [0] * size
