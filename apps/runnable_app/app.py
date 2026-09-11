"""Standalone runnable HTTP application for integrated SAST+DAST benchmarking."""
from __future__ import annotations

import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from pathlib import Path

from apps.runnable_app.database import init_db
from apps.runnable_app.handlers import (
    handle_search_users,
    handle_ping_utility,
    handle_view_file,
    handle_add_comment,
    handle_get_comments,
)


class VulnerableAppHandler(BaseHTTPRequestHandler):
    db = init_db()
    data_dir = str(Path(__file__).parent)

    def log_message(self, format, *args):
        # Quiet logger for tests
        pass

    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        if parsed.path == "/health":
            self._send_json(200, {"status": "ok"})
        elif parsed.path == "/search":
            q = params.get("q", [""])[0]
            try:
                users = handle_search_users(self.db, q)
                self._send_json(200, {"results": users})
            except Exception as e:
                self._send_json(500, {"error": str(e)})
        elif parsed.path == "/ping":
            host = params.get("host", ["127.0.0.1"])[0]
            out = handle_ping_utility(host)
            self._send_text(200, out)
        elif parsed.path == "/file":
            name = params.get("name", [""])[0]
            try:
                content = handle_view_file(self.data_dir, name)
                self._send_text(200, content)
            except Exception as e:
                self._send_json(500, {"error": str(e)})
        elif parsed.path == "/comments":
            html = handle_get_comments(self.db)
            self._send_html(200, html)
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/comments":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            try:
                data = json.loads(body)
                cid = handle_add_comment(self.db, data.get("user_id", 1), data.get("content", ""))
                self._send_json(201, {"comment_id": cid})
            except Exception as e:
                self._send_json(500, {"error": str(e)})
        else:
            self._send_json(404, {"error": "not found"})

    def _send_json(self, status: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_text(self, status: int, text: str):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, status: int, html: str):
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def create_server(host: str = "127.0.0.1", port: int = 0) -> HTTPServer:
    return HTTPServer((host, port), VulnerableAppHandler)


if __name__ == "__main__":
    server = create_server(port=8080)
    print("Serving on http://127.0.0.1:8080")
    server.serve_forever()
