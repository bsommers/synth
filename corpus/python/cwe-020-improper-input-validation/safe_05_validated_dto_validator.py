# phase10-generated
from flask import request

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    buf = [0] * (int(dto["q"]) if str(dto["q"]).isdigit() and int(dto["q"]) <= 64 else 0)
    return dto
