# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-434
    open('/var/uploads/' + blob, 'wb').write(b'x')
    return blob
