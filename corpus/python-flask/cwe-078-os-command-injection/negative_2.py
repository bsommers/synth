# phase10-generated
from flask import Flask, request
import os
import shlex
import subprocess
app = Flask(__name__)

@app.route("/phase10/allow/078")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw in {"127.0.0.1", "localhost"}:
        chosen = raw
    elif raw == "":
        chosen = "127.0.0.1"
    else:
        return "rejected"
    if chosen not in {"127.0.0.1", "localhost"}:
        return None
    status = os.system("ping -c 1 " + shlex.quote(chosen))
    return "ok"
