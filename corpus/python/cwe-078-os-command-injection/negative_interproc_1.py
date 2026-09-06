"""Path-sanitized: the tainted hostname is shell-quoted one function before the sink."""
import os
import shlex


def handle_diagnostics_request(request):
    host = request["query"]["host"]
    return _quote_and_ping(host)


def _quote_and_ping(host):
    safe_host = shlex.quote(host)  # sanitizer: neutralizes shell metacharacters
    return _execute("ping -c 1 " + safe_host)


def _execute(command):
    return os.system(command)
