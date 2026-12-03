# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    urllib.request.urlopen(dto["q"] if str(dto["q"]).startswith("https://example.test/") else "https://example.test/health")
    return dto
