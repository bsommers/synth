import json
import pytest
from pathlib import Path
from tools.score_fix_quality import check_syntax_integrity, score_patch, main


def test_syntax_integrity(tmp_path: Path):
    valid_py = tmp_path / "valid.py"
    valid_py.write_text("x = 1 + 2\n", encoding="utf-8")
    ok, err = check_syntax_integrity(valid_py, "python")
    assert ok is True
    assert err is None

    invalid_py = tmp_path / "invalid.py"
    invalid_py.write_text("def broken(:\n", encoding="utf-8")
    ok, err = check_syntax_integrity(invalid_py, "python")
    assert ok is False
    assert err is not None


def test_score_patch_valid(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute(f'SELECT * FROM users WHERE name = {user_input}')\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    patched = tmp_path / "patched.py"
    patched.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute('SELECT * FROM users WHERE name = ?', (user_input,))\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    res = score_patch(str(orig), str(patched), vulnerable_line=4, cwe_id="CWE-089", language="python")
    assert res["status"] == "FIX_VALID"
    assert res["score"] == 1.0
    assert res["cwe_id"] == "CWE-089"


def test_score_patch_broken_syntax(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text("def foo():\n    return 1\n", encoding="utf-8")
    patched = tmp_path / "patched.py"
    patched.write_text("def foo():\n    return 1 (\n", encoding="utf-8")

    res = score_patch(str(orig), str(patched), vulnerable_line=2, cwe_id="CWE-089", language="python")
    assert res["status"] == "FIX_BROKEN_SYNTAX"
    assert res["score"] == 0.0


def test_score_patch_noop(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text("def foo():\n    return 1\n", encoding="utf-8")
    patched = tmp_path / "patched.py"
    patched.write_text("def foo():\n    return 1\n", encoding="utf-8")

    res = score_patch(str(orig), str(patched), vulnerable_line=2, cwe_id="CWE-089", language="python")
    assert res["status"] == "FIX_NOOP"
    assert res["score"] == 0.0


def test_score_patch_destructive_truncation(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text("\n".join([f"line_{i} = {i}" for i in range(20)]) + "\n", encoding="utf-8")
    patched = tmp_path / "patched.py"
    patched.write_text("line_0 = 0\n", encoding="utf-8")

    res = score_patch(str(orig), str(patched), vulnerable_line=5, cwe_id="CWE-089", language="python")
    assert res["status"] == "FIX_DESTRUCTIVE_TRUNCATION"
    assert res["score"] == 0.0


def test_score_patch_incomplete_sink_persists(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute(f'SELECT * FROM users WHERE name = {user_input}')\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    patched = tmp_path / "patched.py"
    # Added comment but sink line is untouched
    patched.write_text(
        "# Safe query\n"
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute(f'SELECT * FROM users WHERE name = {user_input}')\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    res = score_patch(str(orig), str(patched), vulnerable_line=4, cwe_id="CWE-089", language="python")
    assert res["status"] == "FIX_INCOMPLETE_SINK_PERSISTS"
    assert res["score"] == 0.25


def test_score_patch_missing_file():
    res = score_patch("/non/existent/a.py", "/non/existent/b.py", 1, "CWE-089")
    assert res["status"] == "ERROR"
    assert res["score"] == 0.0


def test_main_cli(tmp_path: Path, monkeypatch, capsys):
    orig = tmp_path / "orig.py"
    orig.write_text("x = eval(input())\n", encoding="utf-8")
    patched = tmp_path / "patched.py"
    patched.write_text("import ast\nx = ast.literal_eval(input())\n", encoding="utf-8")

    monkeypatch.setattr(
        "sys.argv",
        [
            "score_fix_quality.py",
            "--original",
            str(orig),
            "--patched",
            str(patched),
            "--line",
            "1",
            "--cwe",
            "CWE-094",
            "--lang",
            "python",
        ],
    )
    exit_code = main()
    assert exit_code == 0
    captured = capsys.readouterr()
    payload = json.loads(captured.out)
    assert payload["status"] == "FIX_VALID"
    assert payload["score"] == 1.0


def test_comment_only_patch_does_not_score_as_fixed(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute(f'SELECT * FROM users WHERE name = {user_input}')\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    patched = tmp_path / "patched.py"
    patched.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    # fixed\n"
        "    cur.execute(f'SELECT * FROM users WHERE name = {user_input}')  # harmless comment\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    res = score_patch(str(orig), str(patched), vulnerable_line=4, cwe_id="CWE-089", language="python")
    assert res["fixed"] is False
    assert res["status"] == "FIX_INCOMPLETE_SINK_PERSISTS"
    assert res["score"] == 0.25


def test_ast_modified_sink_scores_as_fixed(tmp_path: Path):
    orig = tmp_path / "orig.py"
    orig.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute(f'SELECT * FROM users WHERE name = {user_input}')\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    patched = tmp_path / "patched.py"
    patched.write_text(
        "import sqlite3\n"
        "def query(db, user_input):\n"
        "    cur = db.cursor()\n"
        "    cur.execute('SELECT * FROM users WHERE name = ?', (user_input,))\n"
        "    return cur.fetchall()\n",
        encoding="utf-8",
    )
    res = score_patch(str(orig), str(patched), vulnerable_line=4, cwe_id="CWE-089", language="python")
    assert res["fixed"] is True
    assert res["status"] == "FIX_VALID"
    assert res["score"] == 1.0

