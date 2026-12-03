# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-079
    page = "<div>" + blob + "</div>"
    return blob
