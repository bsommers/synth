from flask import Flask, request, Response
app = Flask(__name__)

def render_html_response(content):
    # GOLD: CWE-079
    return Response(content, mimetype="text/html")

@app.route("/interproc_xss")
def handle_xss():
    # SOURCE: CWE-079
    user_str = request.args.get("q", "")
    body = f"<b>Results for: {user_str}</b>"
    return render_html_response(body)
