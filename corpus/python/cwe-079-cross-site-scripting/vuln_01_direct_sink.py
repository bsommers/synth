# phase10-generated
from flask import request
import html
import markupsafe

def handle():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    # GOLD: CWE-079
    page = "<div>" + raw + "</div>"
    return raw
