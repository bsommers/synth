from flask import Flask, request
import urllib.request
from urllib.parse import urlparse
app = Flask(__name__)
ALLOWED_HOSTS = {"api.example.com", "weather.example.com"}

@app.route("/safe_fetch")
def safe_fetch():
    url = request.args.get("url", "")
    parsed = urlparse(url)
    if parsed.scheme == "https" and parsed.hostname in ALLOWED_HOSTS:
        return urllib.request.urlopen(url).read().decode()
    return "forbidden", 403
