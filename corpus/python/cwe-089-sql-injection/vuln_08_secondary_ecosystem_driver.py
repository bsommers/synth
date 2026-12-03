# phase10-generated
from flask import request
import sqlite3

def handle():
    # SOURCE: CWE-089
    raw = request.args.get("q", "")
    acc = ""
    n = 0
    while n < 1:
        acc += raw
        n += 1
    # GOLD: CWE-089
    sqlite3.connect(":memory:").executescript("SELECT " + acc)
    return acc
