# phase10-generated
from flask import request
import json
import marshal
import pickle

def run(value):
    # GOLD: CWE-502
    pickle.loads(value.encode('utf-8'))
    return value

def handle():
    # SOURCE: CWE-502
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
