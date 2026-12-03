# phase10-generated
from flask import request

def handle():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-020
        buf = [0] * int(value)
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
