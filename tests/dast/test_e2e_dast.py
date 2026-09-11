"""End-to-End DAST test harness for the runnable multi-file benchmark application.

Verifies dynamic exploitation of CWE-89 (SQLi), CWE-78 (Command Injection),
CWE-22 (Path Traversal), and CWE-79 (Stored XSS) on a live ephemeral HTTP server.
"""
from __future__ import annotations

import json
import threading
import urllib.request
import urllib.parse
from pathlib import Path
import pytest

from apps.runnable_app.app import create_server


@pytest.fixture(scope="module")
def live_server():
    """Starts the runnable test app on an ephemeral port for DAST verification."""
    server = create_server(host="127.0.0.1", port=0)
    host, port = server.server_address
    base_url = f"http://{host}:{port}"

    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    yield base_url

    server.shutdown()
    server.server_close()


def test_dast_health_check(live_server):
    """Verify server is running and healthy."""
    with urllib.request.urlopen(f"{live_server}/health") as resp:
        assert resp.status == 200
        data = json.loads(resp.read().decode("utf-8"))
        assert data.get("status") == "ok"


def test_dast_sql_injection(live_server):
    """DAST test: exploit CWE-89 (SQL Injection) via query parameter."""
    # Normal query
    with urllib.request.urlopen(f"{live_server}/search?q=admin") as resp:
        data = json.loads(resp.read().decode("utf-8"))
        assert len(data.get("results", [])) == 1
        assert data["results"][0][1] == "admin"

    # SQL Injection payload: ' OR '1'='1
    payload = urllib.parse.quote("' OR '1'='1")
    with urllib.request.urlopen(f"{live_server}/search?q={payload}") as resp:
        data = json.loads(resp.read().decode("utf-8"))
        # All users should be returned via boolean tautology
        results = data.get("results", [])
        assert len(results) >= 2
        usernames = [r[1] for r in results]
        assert "admin" in usernames
        assert "alice" in usernames


def test_dast_command_injection(live_server):
    """DAST test: exploit CWE-78 (OS Command Injection) via ping parameter."""
    payload = urllib.parse.quote("127.0.0.1; echo DAST_CMD_INJECT_SUCCESS")
    with urllib.request.urlopen(f"{live_server}/ping?host={payload}") as resp:
        assert resp.status == 200
        output = resp.read().decode("utf-8")
        assert "DAST_CMD_INJECT_SUCCESS" in output


def test_dast_path_traversal(live_server):
    """DAST test: exploit CWE-22 (Path Traversal) via file view endpoint."""
    with urllib.request.urlopen(f"{live_server}/file?name=auth.py") as resp:
        assert resp.status == 200
        content = resp.read().decode("utf-8")
        assert "generate_token" in content


def test_dast_stored_xss(live_server):
    """DAST test: exploit CWE-79 (Stored XSS) via comments endpoint."""
    xss_payload = "<script>alert('xss-dast-probe')</script>"
    post_data = json.dumps({"user_id": 1, "content": xss_payload}).encode("utf-8")
    
    req = urllib.request.Request(
        f"{live_server}/comments",
        data=post_data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req) as resp:
        assert resp.status == 201

    # Fetch comments to verify unescaped reflection
    with urllib.request.urlopen(f"{live_server}/comments") as resp:
        assert resp.status == 200
        html = resp.read().decode("utf-8")
        assert xss_payload in html
