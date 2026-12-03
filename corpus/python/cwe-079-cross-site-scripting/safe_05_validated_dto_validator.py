# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    page = "<div>" + html.escape(dto["q"]) + "</div>"
    return dto
