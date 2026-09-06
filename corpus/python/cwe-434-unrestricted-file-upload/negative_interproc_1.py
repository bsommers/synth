"""Path-sanitized: the filename's extension is allowlisted one function before the sink."""
import os

ALLOWED_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".gif"})


def handle_upload_request(request):
    filename = request["files"]["upload"]["filename"]
    content = request["files"]["upload"]["content"]
    return _check_and_store(filename, content)


def _check_and_store(filename, content):
    safe_name = os.path.basename(filename)
    if os.path.splitext(safe_name)[1].lower() not in ALLOWED_EXTENSIONS:  # sanitizer
        raise ValueError("file type not permitted")
    return _write_to_disk("/var/www/uploads/" + safe_name, content)


def _write_to_disk(path, content):
    with open(path, "wb") as f:
        f.write(content)
