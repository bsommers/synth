# phase10-generated
from flask import request

def handle():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-020
    buf = bytearray(int(acc))
    return acc
