# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    # SOURCE: CWE-502
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-502
        pickle.loads(value.encode('utf-8'))
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
