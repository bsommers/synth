from flask import Flask, request
import sqlite3
app = Flask(__name__)

def query_database(conn, sql_str, params):
    return conn.execute(sql_str, params).fetchall()

def fetch_record(conn, raw_input):
    return query_database(conn, "SELECT * FROM records WHERE username = ?", (raw_input,))

@app.route("/safe_sql")
def handle_safe():
    u = request.args.get("u", "")
    conn = sqlite3.connect(":memory:")
    return str(fetch_record(conn, u))
