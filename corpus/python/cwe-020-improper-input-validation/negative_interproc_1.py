"""Path-sanitized: the requested size is range-checked one function before it is used."""

MAX_BUFFER = 1 << 20


def handle_allocation_request(request):
    requested = int(request["query"]["size"])
    return _check_and_prepare(requested)


def _check_and_prepare(requested_size):
    if not 0 < requested_size <= MAX_BUFFER:  # sanitizer: bounds the untrusted size
        raise ValueError("requested size out of range")
    return _allocate(requested_size)


def _allocate(size):
    return [0] * size
