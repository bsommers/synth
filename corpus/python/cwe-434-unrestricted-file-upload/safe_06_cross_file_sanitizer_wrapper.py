# phase10-generated
from flask import request
import os
import pathlib

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    open('/var/uploads/' + os.path.basename(value), 'wb').write(b'x')
    return value
