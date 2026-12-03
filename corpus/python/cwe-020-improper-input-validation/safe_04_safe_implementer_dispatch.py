# phase10-generated
from flask import request

def run(value):
    buf = [0] * (int(value) if str(value).isdigit() and int(value) <= 64 else 0)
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
