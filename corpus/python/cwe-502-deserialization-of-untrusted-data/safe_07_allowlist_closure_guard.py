# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    raw = request.args.get("q", "")
    def run(value):
        json.loads(value)
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
