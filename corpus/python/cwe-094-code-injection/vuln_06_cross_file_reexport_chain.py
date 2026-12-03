# phase10-generated
from flask import request
import ast

def entry():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-094
    eval(value)
    return value
