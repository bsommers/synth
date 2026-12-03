# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-022
        data = open('/var/data/' + value, 'r').read()
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
