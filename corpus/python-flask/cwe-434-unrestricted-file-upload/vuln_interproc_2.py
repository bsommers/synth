# phase10-generated
from flask import Flask, request
import os
import pathlib
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-434
    open(value, 'wb').write(b'x')
    return value

@app.route("/phase10/434")
def handle_phase10():
    # SOURCE: CWE-434
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = acc
    return _finish(payload)
