# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    # SOURCE: CWE-502
    raw = request.args.get("q", "")
    # GOLD: CWE-502
    pickle.loads(raw.encode('utf-8'))
    return raw
