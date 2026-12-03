# phase10-generated
from flask import Flask, request
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-020
    buf = [0] * int(value)
    return value

@app.route("/phase10/020")
def handle_phase10():
    # SOURCE: CWE-020
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = acc
    return _finish(payload)
