# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    raw = request.args.get("q", "")
    page = "<div>" + html.escape(raw) + "</div>"
    return raw
