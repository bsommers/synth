# phase10-generated
from flask import Flask, request
import sqlite3
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-089
    sqlite3.connect(":memory:").execute(value)
    return value

@app.route("/phase10/089")
def handle_phase10():
    # SOURCE: CWE-089
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = "SELECT * FROM t WHERE n = '" + acc + "'"
    return _finish(payload)
