# phase10-generated
from flask import request
import ast

def handle():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    # GOLD: CWE-094
    eval(raw)
    return raw
