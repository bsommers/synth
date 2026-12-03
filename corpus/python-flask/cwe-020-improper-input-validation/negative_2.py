# phase10-generated
from flask import Flask, request
app = Flask(__name__)

@app.route("/phase10/allow/020")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw in {"127.0.0.1", "localhost"}:
        chosen = raw
    elif raw == "":
        chosen = "127.0.0.1"
    else:
        return "rejected"
    buf = [0] * (int(chosen) if str(chosen).isdigit() and int(chosen) <= 64 else 0)
    return "ok"
