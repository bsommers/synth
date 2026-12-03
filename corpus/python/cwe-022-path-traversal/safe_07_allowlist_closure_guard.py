# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    def run(value):
        data = open('/var/data/' + os.path.basename(value), 'r').read()
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
