from flask import Flask, request
import sqlite3
app = Flask(__name__)

@app.route("/search")
def search_items():
    query = request.args.get("q", "")
    conn = sqlite3.connect(":memory:")
    # GOLD: CWE-089
    return str(conn.execute("SELECT * FROM items WHERE desc LIKE '%" + query + "%'").fetchall())
