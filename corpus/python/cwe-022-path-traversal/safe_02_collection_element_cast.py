# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    data = open('/var/data/' + os.path.basename(blob), 'r').read()
    return blob
