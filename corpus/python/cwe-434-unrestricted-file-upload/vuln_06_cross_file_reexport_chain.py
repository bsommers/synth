# phase10-generated
from flask import request
import os
import pathlib

def entry():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-434
    open('/var/uploads/' + value, 'wb').write(b'x')
    return value
