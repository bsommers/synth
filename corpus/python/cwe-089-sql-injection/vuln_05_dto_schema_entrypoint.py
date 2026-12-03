# phase10-generated
from flask import request
import sqlite3

def handle():
    # SOURCE: CWE-089
    raw = request.args.get("q", "")
    dto = {'q': raw, 'op': 'use'}
    # GOLD: CWE-089
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = '" + dto["q"] + "'")
    return dto
