# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    urllib.request.urlopen("https://example.test/health")
    return acc
