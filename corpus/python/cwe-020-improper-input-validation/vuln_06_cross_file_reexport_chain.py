# phase10-generated
from flask import request

def entry():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-020
    buf = [0] * int(value)
    return value
