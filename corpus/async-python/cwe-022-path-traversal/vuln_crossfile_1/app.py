"""Asynchronous file request handler. Receives path and invokes worker."""
import asyncio
from worker import read_file_contents

BASE_DIR = "/var/data/files"


async def handle_download(request):
    # SOURCE: CWE-022
    filename = request["query"]["name"]
    target_path = f"{BASE_DIR}/{filename}"
    return await read_file_contents(target_path)
