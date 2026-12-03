# phase10-generated
from flask import request
import ast

def handle():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-094
        eval(value)
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
