# phase10-generated
from flask import request
import os
import pathlib

def run(value):
    # GOLD: CWE-022
    data = open('/var/data/' + value, 'r').read()
    return value

def handle():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
