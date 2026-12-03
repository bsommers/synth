# phase10-generated
from flask import request
import json
import marshal
import pickle

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    json.loads(value)
    return value
