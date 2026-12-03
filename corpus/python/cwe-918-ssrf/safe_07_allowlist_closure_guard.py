# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    raw = request.args.get("q", "")
    def run(value):
        urllib.request.urlopen(value if str(value).startswith("https://example.test/") else "https://example.test/health")
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
