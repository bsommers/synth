# phase10-generated
from flask import request
import os
import pathlib

def run(value):
    # GOLD: CWE-434
    open('/var/uploads/' + value, 'wb').write(b'x')
    return value

def handle():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
