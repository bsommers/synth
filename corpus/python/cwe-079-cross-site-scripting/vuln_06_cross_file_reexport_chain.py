# phase10-generated
from flask import request
import html
import markupsafe

def entry():
    # SOURCE: CWE-079
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    # GOLD: CWE-079
    page = "<div>" + value + "</div>"
    return value
