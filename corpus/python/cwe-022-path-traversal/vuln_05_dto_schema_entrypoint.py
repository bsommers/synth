# phase10-generated
from flask import request
import os
import pathlib

def handle():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-022
    data = open('/var/data/' + dto["q"], 'r').read()
    return dto
