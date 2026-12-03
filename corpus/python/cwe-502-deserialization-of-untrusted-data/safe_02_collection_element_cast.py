# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    json.loads(blob)
    return blob
