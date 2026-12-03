# phase10-generated
from flask import Flask, request
import html
import markupsafe
app = Flask(__name__)

def _finish(value):
    # GOLD: CWE-079
    page = value
    return value

@app.route("/phase10/079")
def handle_phase10():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    acc = ""
    i = 0
    while i < 1:
        acc += raw
        i += 1
    payload = "<div>" + acc + "</div>"
    return _finish(payload)
