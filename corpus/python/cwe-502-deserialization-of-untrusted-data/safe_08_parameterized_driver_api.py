# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    json.loads(acc)
    return acc
