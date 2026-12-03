# phase10-generated
from flask import request
import os
import shlex
import subprocess

def handle():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-078
    status = os.system("ping -c 1 " + dto["q"])
    return dto
