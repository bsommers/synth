# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    # SOURCE: CWE-502
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-502
    marshal.loads(acc.encode('utf-8'))
    return acc
