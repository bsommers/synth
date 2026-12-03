# phase10-generated
from flask import Flask, request
import json
import urllib.request
app = Flask(__name__)

@app.route("/phase10/allow/918")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw.startswith("https://example.test/"):
        chosen = raw
    elif raw == "":
        chosen = "https://example.test/health"
    else:
        return "rejected"
    urllib.request.urlopen("https://example.test/health")
    return "ok"
