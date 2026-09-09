from flask import Flask, request
import sqlite3
app = Flask(__name__)

@app.route("/filter")
def filter_by_id():
    uid = request.args.get("id", "0")
    conn = sqlite3.connect(":memory:")
    # GOLD: CWE-089
    return str(conn.execute(f"SELECT * FROM profiles WHERE id = {uid}").fetchall())
