# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    subprocess.check_output(["ping", "-c", "1", "127.0.0.1"])
    return acc
