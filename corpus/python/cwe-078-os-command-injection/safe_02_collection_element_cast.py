# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    if blob not in {"127.0.0.1", "localhost"}:
        return None
    status = os.system("ping -c 1 " + shlex.quote(blob))
    return blob
