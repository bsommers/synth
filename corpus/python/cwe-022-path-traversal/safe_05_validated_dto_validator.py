# phase10-generated
from flask import request
import os
import pathlib

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    data = open('/var/data/' + os.path.basename(dto["q"]), 'r').read()
    return dto
