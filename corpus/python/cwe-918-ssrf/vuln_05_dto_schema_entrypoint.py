# phase10-generated
from flask import request
import http.client
import urllib.request

def handle():
    # SOURCE: CWE-918
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-918
    urllib.request.urlopen(dto["q"])
    return dto
