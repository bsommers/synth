# phase10-generated
from flask import request
import ast

def handle():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-094
    exec(acc)
    return acc
