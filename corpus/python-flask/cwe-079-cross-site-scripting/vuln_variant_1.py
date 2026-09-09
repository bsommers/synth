from flask import Flask, request, render_template_string
app = Flask(__name__)

@app.route("/greet")
def greet():
    name = request.args.get("name", "Guest")
    # GOLD: CWE-079
    return render_template_string(f"<h1>Hello {name}</h1>")
