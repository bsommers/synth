# phase10-generated
from flask import request
import os
import shlex
import subprocess

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    if value not in {"127.0.0.1", "localhost"}:
        return None
    status = os.system("ping -c 1 " + shlex.quote(value))
    return value
