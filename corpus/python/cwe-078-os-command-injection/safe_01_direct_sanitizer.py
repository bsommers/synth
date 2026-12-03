# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    raw = request.args.get("q", "")
    if raw not in {"127.0.0.1", "localhost"}:
        return None
    status = os.system("ping -c 1 " + shlex.quote(raw))
    return raw
