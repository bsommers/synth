# phase10-generated
from flask import Flask, request
import os
import pathlib
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-022
    data = open(value, 'r').read()
    return value

@app.route("/phase10/022")
def handle_phase10():
    # SOURCE: CWE-022
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = "/var/data/" + acc
    return _finish(payload)
