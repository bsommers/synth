# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    # SOURCE: CWE-918
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-918
    urllib.request.urlopen(blob)
    return blob
