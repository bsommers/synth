# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-434
        open('/var/uploads/' + value, 'wb').write(b'x')
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
