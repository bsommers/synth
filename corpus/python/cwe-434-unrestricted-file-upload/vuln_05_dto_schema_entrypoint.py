# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-434
    open('/var/uploads/' + dto["q"], 'wb').write(b'x')
    return dto
