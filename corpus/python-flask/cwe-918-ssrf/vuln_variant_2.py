from flask import Flask, request
import urllib.request
app = Flask(__name__)

@app.route("/proxy")
def proxy_request():
    target = request.args.get("endpoint", "http://example.com")
    # GOLD: CWE-918
    req = urllib.request.Request(target)
    return urllib.request.urlopen(req).read().decode()
