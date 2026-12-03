# phase10-generated
from flask import request
import http.client
import urllib.request

def entry():
    # SOURCE: CWE-918
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-918
    urllib.request.urlopen(value)
    return value
