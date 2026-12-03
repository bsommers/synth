# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-078
        status = os.system("ping -c 1 " + value)
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
