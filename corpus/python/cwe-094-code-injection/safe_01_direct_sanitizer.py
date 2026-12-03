# phase10-generated
from flask import request
import ast

def handle():
    raw = request.args.get("q", "")
    ast.literal_eval(raw)
    return raw
