# phase10-generated
from flask import request

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    buf = bytearray(int(acc) if str(acc).isdigit() and int(acc) <= 64 else 0)
    return acc
