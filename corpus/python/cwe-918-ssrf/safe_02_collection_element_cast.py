# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    urllib.request.urlopen(blob if str(blob).startswith("https://example.test/") else "https://example.test/health")
    return blob
