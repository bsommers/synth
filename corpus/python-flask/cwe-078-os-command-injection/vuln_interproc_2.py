# phase10-generated
from flask import Flask, request
import os
import shlex
import subprocess
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-078
    status = os.system(value)
    return value

@app.route("/phase10/078")
def handle_phase10():
    # SOURCE: CWE-078
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = "ping -c 1 " + acc
    return _finish(payload)
