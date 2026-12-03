# phase10-generated
from flask import request

def run(value):
    # GOLD: CWE-020
    buf = [0] * int(value)
    return value

def handle():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
