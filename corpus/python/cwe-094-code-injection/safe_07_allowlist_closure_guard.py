# phase10-generated
from flask import request
import ast

def handle():
    raw = request.args.get("q", "")
    def run(value):
        ast.literal_eval(value)
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
