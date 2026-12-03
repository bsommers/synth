# phase10-generated
from flask import request
import ast

def handle():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-094
    eval(blob)
    return blob
