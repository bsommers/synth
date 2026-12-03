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
    data = open('/var/data/' + os.path.basename(value), 'r').read()
    return value
