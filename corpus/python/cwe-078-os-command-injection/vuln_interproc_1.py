"""Inter-procedural: the tainted hostname crosses two function boundaries before the sink."""
import os


def handle_diagnostics_request(request):
    # SOURCE: CWE-078
    host = request["query"]["host"]
    return _run_ping(host)


def _run_ping(host):
    return _execute("ping -c 1 " + host)


def _execute(command):
    # GOLD: CWE-078
    return os.system(command)
