# phase10-generated
from flask import request
import os
import shlex
import subprocess

def run(value):
    # GOLD: CWE-078
    status = os.system("ping -c 1 " + value)
    return value

def handle():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
