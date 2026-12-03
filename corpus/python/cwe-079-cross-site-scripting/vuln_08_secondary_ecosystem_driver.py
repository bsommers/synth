# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-079
    page = markupsafe.Markup(acc)
    return acc
