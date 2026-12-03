# phase10-generated
from flask import request
import ast

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    ast.literal_eval(dto["q"])
    return dto
