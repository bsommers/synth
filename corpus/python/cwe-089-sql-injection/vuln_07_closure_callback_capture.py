# phase10-generated
from flask import request
import sqlite3

def handle():
    # SOURCE: CWE-089
    raw = request.args.get("q", "")
    def run(value):
        # GOLD: CWE-089
        sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = '" + value + "'")
        return value
    apply = lambda fn, value: fn(value)
    return apply(run, raw)
