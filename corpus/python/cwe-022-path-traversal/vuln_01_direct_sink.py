# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    # GOLD: CWE-022
    data = open('/var/data/' + raw, 'r').read()
    return raw
