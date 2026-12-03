# phase10-generated
from flask import request
import json
import marshal
import pickle

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    json.loads(dto["q"])
    return dto
