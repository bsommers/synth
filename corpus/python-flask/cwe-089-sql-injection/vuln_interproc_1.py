from flask import Flask, request
import sqlite3
app = Flask(__name__)

def query_database(conn, sql_str):
    # GOLD: CWE-089
    return conn.execute(sql_str).fetchall()

@app.route("/interproc_sql")
def handle_sql():
    # SOURCE: CWE-089
    u = request.args.get("u", "")
    conn = sqlite3.connect(":memory:")
    sql = f"SELECT * FROM records WHERE username = '{u}'"
    return str(query_database(conn, sql))
