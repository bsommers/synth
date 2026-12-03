# phase10-generated
from flask import request
import ast

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    ast.literal_eval(value)
    return value
