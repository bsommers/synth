# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    page = "<div>" + html.escape(blob) + "</div>"
    return blob
