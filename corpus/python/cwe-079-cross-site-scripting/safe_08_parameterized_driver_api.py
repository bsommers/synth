# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    page = str(markupsafe.escape(acc))
    return acc
