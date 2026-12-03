# phase10-generated
from flask import request
import ast

def handle():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-094
    eval(dto["q"])
    return dto
