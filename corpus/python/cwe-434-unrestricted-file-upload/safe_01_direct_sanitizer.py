# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    open('/var/uploads/' + os.path.basename(raw), 'wb').write(b'x')
    return raw
