# phase10-generated
from flask import request

def handle():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-020
    buf = [0] * int(dto["q"])
    return dto
