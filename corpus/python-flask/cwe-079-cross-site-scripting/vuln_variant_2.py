from flask import Flask, request, Response
app = Flask(__name__)

@app.route("/view")
def view_comment():
    comment = request.args.get("comment", "")
    # GOLD: CWE-079
    return Response(f"<p>{comment}</p>", mimetype="text/html")
