# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    # SOURCE: CWE-918
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-918
        urllib.request.urlopen(value)
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
