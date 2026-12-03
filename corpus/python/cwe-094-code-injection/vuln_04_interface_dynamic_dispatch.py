# phase10-generated
from flask import request
import ast

def run(value):
    # GOLD: CWE-094
    eval(value)
    return value

def handle():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
