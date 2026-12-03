# phase10-generated
from flask import Flask, request
import os
import shlex
import subprocess
app = Flask(__name__)

@app.route("/phase10/charset/078")
def charset_phase10():
    raw = request.args.get("q", "")
    i = 0
    while i < len(raw):
        if raw[i] not in "0123456789.":
            return "rejected"
        i += 1
    match raw:
        case "127.0.0.1":
            return "loopback"
        case _:
            return "checked"
