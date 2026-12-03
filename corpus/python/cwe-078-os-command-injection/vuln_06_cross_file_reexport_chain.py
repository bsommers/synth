# phase10-generated
from flask import request
import os
import shlex
import subprocess

def entry():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-078
    status = os.system("ping -c 1 " + value)
    return value
