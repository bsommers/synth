# phase10-generated
from flask import request
import ast

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    ast.literal_eval(blob)
    return blob
