from flask import Flask, request
import urllib.request
app = Flask(__name__)

@app.route("/fetch")
def fetch_url():
    url = request.args.get("url", "")
    # GOLD: CWE-918
    return urllib.request.urlopen(url).read().decode()
