# phase10-generated
from flask import request
import sqlite3

def handle():
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = ?", (dto["q"],))
    return dto
