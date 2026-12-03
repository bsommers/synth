# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    raw = request.args.get("q", "")
    json.loads(raw)
    return raw
