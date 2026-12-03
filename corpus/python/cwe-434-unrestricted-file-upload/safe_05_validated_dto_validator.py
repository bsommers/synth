# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    open('/var/uploads/' + os.path.basename(dto["q"]), 'wb').write(b'x')
    return dto
