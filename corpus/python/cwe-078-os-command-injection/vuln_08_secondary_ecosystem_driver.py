# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-078
    subprocess.run("ping -c 1 " + acc, shell=True)
    return acc
