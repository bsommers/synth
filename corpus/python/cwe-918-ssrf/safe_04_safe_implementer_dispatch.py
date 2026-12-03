# phase10-generated
from flask import request
import http.client
import urllib.request

def run(value):
    urllib.request.urlopen(value if str(value).startswith("https://example.test/") else "https://example.test/health")
    return value

def handle():
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
