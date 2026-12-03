# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    # GOLD: CWE-434
    open('/var/uploads/' + raw, 'wb').write(b'x')
    return raw
