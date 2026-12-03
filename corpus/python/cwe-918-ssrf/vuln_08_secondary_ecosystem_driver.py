# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    # SOURCE: CWE-918
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-918
    http.client.HTTPConnection(acc).request("GET", "/")
    return acc
