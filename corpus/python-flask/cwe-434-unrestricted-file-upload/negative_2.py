# phase10-generated
from flask import Flask, request
import os
import pathlib
app = Flask(__name__)

@app.route("/phase10/allow/434")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw in {"127.0.0.1", "localhost"}:
        chosen = raw
    elif raw == "":
        chosen = "127.0.0.1"
    else:
        return "rejected"
    open('/var/uploads/' + os.path.basename(chosen), 'wb').write(b'x')
    return "ok"
