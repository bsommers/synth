# phase10-generated
from flask import request
import os
import shlex
import subprocess

def run(value):
    if value not in {"127.0.0.1", "localhost"}:
        return None
    status = os.system("ping -c 1 " + shlex.quote(value))
    return value

def handle():
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
