# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-434
    pathlib.Path('/var/uploads', acc).write_bytes(b'x')
    return acc
