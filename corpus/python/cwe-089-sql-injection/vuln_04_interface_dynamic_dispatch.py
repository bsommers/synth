# phase10-generated
from flask import request
import sqlite3

def run(value):
    # GOLD: CWE-089
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = '" + value + "'")
    return value

def handle():
    # SOURCE: CWE-089
    raw = request.args.get("q", "")
    kind = "primary"
    if kind == "primary":
        return run(raw)
    elif kind == "backup":
        return run(raw)
    else:
        return run(raw)
