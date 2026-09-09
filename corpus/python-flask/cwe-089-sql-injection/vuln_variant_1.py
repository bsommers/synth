from flask import Flask, request
import sqlite3
app = Flask(__name__)

@app.route("/user")
def get_user():
    user = request.args.get("user", "")
    conn = sqlite3.connect(":memory:")
    # GOLD: CWE-089
    return str(conn.execute(f"SELECT * FROM accounts WHERE name = '{user}'").fetchall())
