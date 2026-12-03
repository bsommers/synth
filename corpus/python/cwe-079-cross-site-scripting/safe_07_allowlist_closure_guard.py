# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    raw = request.args.get("q", "")
    def run(value):
        page = "<div>" + html.escape(value) + "</div>"
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
