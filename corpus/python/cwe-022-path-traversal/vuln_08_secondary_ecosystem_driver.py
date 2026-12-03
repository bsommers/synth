# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-022
    data = pathlib.Path('/var/data', acc).read_text()
    return acc
