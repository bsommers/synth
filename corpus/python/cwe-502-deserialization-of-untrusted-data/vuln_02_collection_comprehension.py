# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    # SOURCE: CWE-502
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-502
    pickle.loads(blob.encode('utf-8'))
    return blob
