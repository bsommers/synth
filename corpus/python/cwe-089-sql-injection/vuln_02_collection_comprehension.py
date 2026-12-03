# phase10-generated
from flask import request
import sqlite3

def handle():
    # SOURCE: CWE-089
    raw = request.args.get("q", "")
    parts = [raw for _ in range(1)]
    blob = "".join(parts)
    # GOLD: CWE-089
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = '" + blob + "'")
    return blob
