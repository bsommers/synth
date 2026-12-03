# phase10-generated
from flask import Flask, request
import ast
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-094
    eval(value)
    return value

@app.route("/phase10/094")
def handle_phase10():
    # SOURCE: CWE-094
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = acc
    return _finish(payload)
