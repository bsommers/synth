# phase10-generated
from flask import request
import sqlite3

def handle():
    raw = request.args.get("q", "")
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = ?", (raw,))
    return raw
