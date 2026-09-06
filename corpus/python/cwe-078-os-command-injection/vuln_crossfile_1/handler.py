"""Request handler. The tainted hostname enters here and leaves for another module."""
from shell import ping_host


def handle_diagnostics_request(request):
    host = request["query"]["host"]
    return ping_host(host)
