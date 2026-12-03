# phase10-generated
from flask import request

def handle():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-020
    buf = [0] * int(blob)
    return blob
