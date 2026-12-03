# phase10-generated
from flask import request
import html
import markupsafe

def run(value):
    # GOLD: CWE-079
    page = "<div>" + value + "</div>"
    return value

def handle():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
