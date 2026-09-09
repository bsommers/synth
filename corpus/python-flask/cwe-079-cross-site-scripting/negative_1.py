from flask import Flask, request
import html
app = Flask(__name__)

@app.route("/safe_greet")
def safe_greet():
    name = request.args.get("name", "Guest")
    safe_name = html.escape(name)
    return f"<h1>Hello {safe_name}</h1>"
