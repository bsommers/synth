"""Inter-procedural: the unvalidated size crosses two function boundaries before it is used."""


def handle_allocation_request(request):
    # SOURCE: CWE-020
    requested = int(request["query"]["size"])
    return _prepare_buffer(requested)


def _prepare_buffer(requested_size):
    return _allocate(requested_size)


def _allocate(size):
    # GOLD: CWE-020
    return [0] * size
