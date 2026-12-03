# phase10-generated
from flask import request
import sqlite3

def entry():
    raw = request.args.get("q", "")
    return mid(raw)

def mid(value):
    return sink(value)

def sink(value):
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = ?", (value,))
    return value
