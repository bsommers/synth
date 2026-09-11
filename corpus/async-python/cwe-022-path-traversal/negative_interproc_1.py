"""Path-sanitized: filename is stripped of traversal sequences before reaching the file sink."""
import asyncio
import os


async def handle_file_request(base_dir, request):
    filename = request["query"]["file"]
    return await _sanitize_and_read(base_dir, filename)


async def _sanitize_and_read(base_dir, filename):
    safe_name = os.path.basename(filename)  # sanitizer: strips directory traversal sequences
    path = os.path.join(base_dir, safe_name)
    return await _read_file(path)


async def _read_file(filepath):
    with open(filepath, "r") as f:
        return f.read()
