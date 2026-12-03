# phase10-generated
from flask import request
import os
import pathlib

def entry():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-022
    data = open('/var/data/' + value, 'r').read()
    return value
