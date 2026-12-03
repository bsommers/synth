# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    data = open('/var/data/' + os.path.basename(raw), 'r').read()
    return raw
