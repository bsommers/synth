# phase10-generated
from flask import Flask, request
import json
import urllib.request
app = Flask(__name__)

@app.route("/phase10/charset/918")
def charset_phase10():
    raw = request.args.get("q", "")
    i = 0
    while i < len(raw):
        if raw[i] not in "abcdefghijklmnopqrstuvwxyz:/.":
            return "rejected"
        i += 1
    match raw:
        case "https://example.test/health":
            return "known"
        case _:
            return "checked"
