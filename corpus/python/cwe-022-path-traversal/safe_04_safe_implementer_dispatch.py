# phase10-generated
from flask import request
import os
import pathlib

def run(value):
    data = open('/var/data/' + os.path.basename(value), 'r').read()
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
