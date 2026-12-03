# phase10-generated
from flask import request

def handle():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    # GOLD: CWE-020
    buf = [0] * int(raw)
    return raw
