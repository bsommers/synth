# phase10-generated
from flask import Flask, request
import sqlite3
app = Flask(__name__)

@app.route("/phase10/allow/089")
def allow_phase10():
    raw = request.args.get("q", "")
    if raw in {"127.0.0.1", "localhost"}:
        chosen = raw
    elif raw == "":
        chosen = "127.0.0.1"
    else:
        return "rejected"
    sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = ?", (chosen,))
    return "ok"
