# phase10-generated
from flask import request
import sqlite3

def handle():
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    sqlite3.connect(":memory:").execute("SELECT ?", (acc,))
    return acc
