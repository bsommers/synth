# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    def run(value):
        open('/var/uploads/' + os.path.basename(value), 'wb').write(b'x')
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
