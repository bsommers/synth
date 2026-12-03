# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    raw = request.args.get("q", "")
    urllib.request.urlopen(raw if str(raw).startswith("https://example.test/") else "https://example.test/health")
    return raw
