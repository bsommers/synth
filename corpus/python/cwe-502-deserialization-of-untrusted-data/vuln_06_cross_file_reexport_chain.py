# phase10-generated
from flask import request
import json
import marshal
import pickle

def entry():
    # SOURCE: CWE-502
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-502
    pickle.loads(value.encode('utf-8'))
    return value
