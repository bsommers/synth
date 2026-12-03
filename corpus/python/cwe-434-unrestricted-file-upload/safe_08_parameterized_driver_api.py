# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    pathlib.Path('/var/uploads', os.path.basename(acc)).write_bytes(b'x')
    return acc
