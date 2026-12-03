# phase10-generated
from flask import request
import json
import marshal
import pickle

def run(value):
    json.loads(value)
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
