# phase10-generated
from flask import request
import os
import pathlib

def run(value):
    open('/var/uploads/' + os.path.basename(value), 'wb').write(b'x')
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
