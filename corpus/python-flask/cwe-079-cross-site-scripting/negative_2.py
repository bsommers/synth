# phase10-generated
from flask import Flask, request
import html
import markupsafe
app = Flask(__name__)

@app.route("/phase10/allow/079")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw in {"127.0.0.1", "localhost"}:
        chosen = raw
    elif raw == "":
        chosen = "127.0.0.1"
    else:
        return "rejected"
    page = "<div>" + html.escape(chosen) + "</div>"
    return "ok"
