# phase10-generated
from flask import request
import http.client
import urllib.request

def run(value):
    # GOLD: CWE-918
    urllib.request.urlopen(value)
    return value

def handle():
    # SOURCE: CWE-918
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
