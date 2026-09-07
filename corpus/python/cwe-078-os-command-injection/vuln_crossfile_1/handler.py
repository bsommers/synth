"""Request handler. Composes the tainted command here, then hands it to another module."""
from shell import run_command


def handle_diagnostics_request(request):
    # SOURCE: CWE-078
    host = request["query"]["host"]
    command = "ping -c 1 " + host
    return run_command(command)
