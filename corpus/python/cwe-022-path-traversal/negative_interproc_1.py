"""Path-sanitized: the tainted filename is reduced to its basename one function before the sink."""
import os


def handle_download_request(request):
    filename = request["query"]["file"]
    return _strip_and_read(filename)


def _strip_and_read(filename):
    safe_name = os.path.basename(filename)  # sanitizer: discards any directory component
    return _read_file("/var/www/documents/" + safe_name)


def _read_file(path):
    with open(path) as f:
        return f.read()
