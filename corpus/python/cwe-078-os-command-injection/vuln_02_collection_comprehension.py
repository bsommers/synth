# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-078
    status = os.system("ping -c 1 " + blob)
    return blob
