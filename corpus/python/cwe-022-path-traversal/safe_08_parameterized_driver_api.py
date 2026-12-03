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
    data = pathlib.Path('/var/data', os.path.basename(acc)).read_text()
    return acc
