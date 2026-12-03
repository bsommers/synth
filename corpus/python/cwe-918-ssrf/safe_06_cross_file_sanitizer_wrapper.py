# phase10-generated
from flask import request
import http.client
import urllib.request

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    urllib.request.urlopen(value if str(value).startswith("https://example.test/") else "https://example.test/health")
    return value
