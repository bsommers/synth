# phase10-generated
from flask import request
import html
import markupsafe

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    page = "<div>" + html.escape(value) + "</div>"
    return value
