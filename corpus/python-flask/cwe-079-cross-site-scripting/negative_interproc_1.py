from flask import Flask, request, Response
import html
app = Flask(__name__)

def render_html_response(content):
    return Response(content, mimetype="text/html")

def sanitize_and_render(raw_text):
    escaped = html.escape(raw_text)
    body = f"<b>Results for: {escaped}</b>"
    return render_html_response(body)

@app.route("/safe_xss")
def handle_safe():
    q = request.args.get("q", "")
    return sanitize_and_render(q)
