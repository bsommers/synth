# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-022
    data = open('/var/data/' + blob, 'r').read()
    return blob
