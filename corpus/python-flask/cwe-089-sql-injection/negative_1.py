from flask import Flask, request
import sqlite3
app = Flask(__name__)

@app.route("/safe_user")
def safe_user():
    user = request.args.get("user", "")
    conn = sqlite3.connect(":memory:")
    return str(conn.execute("SELECT * FROM accounts WHERE name = ?", (user,)).fetchall())
