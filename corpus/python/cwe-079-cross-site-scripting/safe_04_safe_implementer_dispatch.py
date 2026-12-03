# phase10-generated
from flask import request
import html
import markupsafe

def run(value):
    page = "<div>" + html.escape(value) + "</div>"
    return value

def handle():
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
