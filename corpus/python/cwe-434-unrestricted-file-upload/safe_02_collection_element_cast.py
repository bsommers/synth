# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    open('/var/uploads/' + os.path.basename(blob), 'wb').write(b'x')
    return blob
