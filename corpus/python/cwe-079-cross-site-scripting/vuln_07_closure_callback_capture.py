# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-079
        page = "<div>" + value + "</div>"
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
