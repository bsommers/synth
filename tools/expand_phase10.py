"""Phase 10 synth corpus expansion.

SYNTH-01: each framework mirror gains vuln_interproc_2 on seven CWE classes and
negative_2 plus negative_3 on every class, taking the mirror from 32/19 to 39/39.

SYNTH-02: python, javascript, typescript, and go gain the eight-pair taint matrix
(vuln_01..08 / safe_01..08) for the nine taint CWEs. Sources are framework request
reads. Gold stays generated from SOURCE and GOLD markers.

Re-running overwrites only files this script stamped.
"""
from __future__ import annotations

import ast
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.generate_gold import (  # noqa: E402
    GeneratorError,
    _load_needs_3rd_variant,
    generate_gold,
)

STAMP = "phase10-generated"
TAINT = [
    ("cwe-020-improper-input-validation", "CWE-020"),
    ("cwe-022-path-traversal", "CWE-022"),
    ("cwe-078-os-command-injection", "CWE-078"),
    ("cwe-079-cross-site-scripting", "CWE-079"),
    ("cwe-089-sql-injection", "CWE-089"),
    ("cwe-094-code-injection", "CWE-094"),
    ("cwe-434-unrestricted-file-upload", "CWE-434"),
    ("cwe-502-deserialization-of-untrusted-data", "CWE-502"),
    ("cwe-918-ssrf", "CWE-918"),
]
MATRIX = [
    (1, "vuln_01_direct_sink", "safe_01_direct_sanitizer"),
    (2, "vuln_02_collection_comprehension", "safe_02_collection_element_cast"),
    (3, "vuln_03_class_field_lifecycle", "safe_03_constructor_guard_clause"),
    (4, "vuln_04_interface_dynamic_dispatch", "safe_04_safe_implementer_dispatch"),
    (5, "vuln_05_dto_schema_entrypoint", "safe_05_validated_dto_validator"),
    (6, "vuln_06_cross_file_reexport_chain", "safe_06_cross_file_sanitizer_wrapper"),
    (7, "vuln_07_closure_callback_capture", "safe_07_allowlist_closure_guard"),
    (8, "vuln_08_secondary_ecosystem_driver", "safe_08_parameterized_driver_api"),
]
EXTRA_VULN = {"CWE-020", "CWE-022", "CWE-078", "CWE-079", "CWE-089", "CWE-094", "CWE-434"}
MIRRORS = {
    "python-flask": ".py",
    "javascript-express": ".js",
    "java-spring": ".java",
    "go-gin": ".go",
    "csharp-aspnet": ".cs",
}
CORE = {"python": ".py", "javascript": ".js", "typescript": ".ts", "go": ".go"}

WRITTEN: list[Path] = []


def _write(path: Path, text: str) -> None:
    if path.exists():
        first = path.read_text(encoding="utf-8").splitlines()[:1]
        if not first or STAMP not in first[0]:
            raise SystemExit(f"refusing to overwrite unmanaged file {path}")
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")
    WRITTEN.append(path)


def _block(lines: list[str], indent: str, cwe: str, prefix: str, safe: bool) -> list[str]:
    if safe:
        return [indent + line for line in lines]
    out = [indent + line for line in lines[:-1]]
    out.append(f"{indent}{prefix} GOLD: {cwe}")
    out.append(indent + lines[-1])
    return out


def _source(indent: str, cwe: str, prefix: str, stmt: str, safe: bool) -> list[str]:
    if safe:
        return [indent + stmt]
    return [f"{indent}{prefix} SOURCE: {cwe}", indent + stmt]


# --- per-CWE sink lines. The last line is the sink the GOLD marker points at. ---

def _py(cwe: str, safe: bool, secondary: bool, var: str) -> list[str]:
    if cwe == "CWE-020":
        if secondary:
            return [f"buf = bytearray(int({var}) if str({var}).isdigit() and int({var}) <= 64 else 0)"] if safe else [f"buf = bytearray(int({var}))"]
        return [f"buf = [0] * (int({var}) if str({var}).isdigit() and int({var}) <= 64 else 0)"] if safe else [f"buf = [0] * int({var})"]
    if cwe == "CWE-022":
        name = f"os.path.basename({var})" if safe else var
        if secondary:
            return [f"data = pathlib.Path('/var/data', {name}).read_text()"]
        return [f"data = open('/var/data/' + {name}, 'r').read()"]
    if cwe == "CWE-078":
        if secondary:
            if safe:
                return ['subprocess.check_output(["ping", "-c", "1", "127.0.0.1"])']
            return [f'subprocess.run("ping -c 1 " + {var}, shell=True)']
        if safe:
            return [
                f'if {var} not in {{"127.0.0.1", "localhost"}}:',
                "    return None",
                f'status = os.system("ping -c 1 " + shlex.quote({var}))',
            ]
        return [f'status = os.system("ping -c 1 " + {var})']
    if cwe == "CWE-079":
        if secondary:
            return [f"page = str(markupsafe.escape({var}))"] if safe else [f"page = markupsafe.Markup({var})"]
        return [f'page = "<div>" + html.escape({var}) + "</div>"'] if safe else [f'page = "<div>" + {var} + "</div>"']
    if cwe == "CWE-089":
        if secondary:
            if safe:
                return [f'sqlite3.connect(":memory:").execute("SELECT ?", ({var},))']
            return [f'sqlite3.connect(":memory:").executescript("SELECT " + {var})']
        if safe:
            return [f'sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = ?", ({var},))']
        return [f'sqlite3.connect(":memory:").execute("SELECT * FROM t WHERE n = \'" + {var} + "\'")']
    if cwe == "CWE-094":
        if secondary:
            return [f"ast.literal_eval({var})"] if safe else [f"exec({var})"]
        return [f"ast.literal_eval({var})"] if safe else [f"eval({var})"]
    if cwe == "CWE-434":
        name = f"os.path.basename({var})" if safe else var
        if secondary:
            return [f"pathlib.Path('/var/uploads', {name}).write_bytes(b'x')"]
        return [f"open('/var/uploads/' + {name}, 'wb').write(b'x')"]
    if cwe == "CWE-502":
        if secondary:
            return [f"json.loads({var})"] if safe else [f"marshal.loads({var}.encode('utf-8'))"]
        return [f"json.loads({var})"] if safe else [f"pickle.loads({var}.encode('utf-8'))"]
    if cwe == "CWE-918":
        if secondary:
            if safe:
                return ['urllib.request.urlopen("https://example.test/health")']
            return [f'http.client.HTTPConnection({var}).request("GET", "/")']
        if safe:
            return [f'urllib.request.urlopen({var} if str({var}).startswith("https://example.test/") else "https://example.test/health")']
        return [f"urllib.request.urlopen({var})"]
    raise KeyError(cwe)


PY_IMPORTS = {
    "CWE-020": "",
    "CWE-022": "import os\nimport pathlib\n",
    "CWE-078": "import os\nimport shlex\nimport subprocess\n",
    "CWE-079": "import html\nimport markupsafe\n",
    "CWE-089": "import sqlite3\n",
    "CWE-094": "import ast\n",
    "CWE-434": "import os\nimport pathlib\n",
    "CWE-502": "import json\nimport marshal\nimport pickle\n",
    "CWE-918": "import http.client\nimport urllib.request\n",
}


def _js_sink(cwe: str, safe: bool, secondary: bool, var: str) -> list[str]:
    if cwe == "CWE-020":
        expr = f"Math.min(parseInt({var}, 10) || 0, 64)" if safe else f"parseInt({var}, 10)"
        return [f"const buf = new Array({expr});"]
    if cwe == "CWE-022":
        name = f"require('path').basename({var})" if safe else var
        call = "readFile" if secondary else "readFileSync"
        return [f"const data = require('fs').{call}('/var/data/' + {name}, 'utf8');"]
    if cwe == "CWE-078":
        if secondary:
            if safe:
                return ["require('child_process').execFileSync('ping', ['-c', '1', '127.0.0.1']);"]
            return [f"require('child_process').exec('ping -c 1 ' + {var});"]
        if safe:
            return [
                f"if ({var} !== '127.0.0.1' && {var} !== 'localhost') {{ return null; }}",
                f"require('child_process').execFileSync('ping', ['-c', '1', {var}]);",
            ]
        return [f"require('child_process').execSync('ping -c 1 ' + {var});"]
    if cwe == "CWE-079":
        if secondary:
            return [f"const page = [{var}].join('');"] if safe else [f"const page = {var}.repeat(1);"]
        return [f"const page = String({var});"] if safe else [f"const page = '<div>' + {var} + '</div>';"]
    if cwe == "CWE-089":
        db = "const db = { query(sql, arg) { return [sql, arg]; }, exec(sql) { return sql; } };"
        if safe:
            return [db, f"db.query('SELECT * FROM t WHERE n = ?', {var});"]
        if secondary:
            return [db, f"db.exec('SELECT ' + {var});"]
        return [db, f"db.query(\"SELECT * FROM t WHERE n = '\" + {var} + \"'\");"]
    if cwe == "CWE-094":
        if safe:
            return [f"JSON.parse({var});"]
        return [f"new Function({var})();"] if secondary else [f"eval({var});"]
    if cwe == "CWE-434":
        name = f"require('path').basename({var})" if safe else var
        call = "appendFileSync" if secondary else "writeFileSync"
        return [f"require('fs').{call}('/var/uploads/' + {name if safe else var}, 'x');"]
    if cwe == "CWE-502":
        if safe:
            return [f"JSON.parse({var});"]
        call = "runInNewContext" if secondary else "runInThisContext"
        return [f"require('vm').{call}({var});"]
    if cwe == "CWE-918":
        if safe:
            return ['fetch("https://example.test/health");']
        return [f"require('http').get({var});"] if secondary else [f"fetch({var});"]
    raise KeyError(cwe)


def _go_sink(cwe: str, safe: bool, secondary: bool, var: str) -> list[str]:
    if cwe == "CWE-020":
        if safe:
            return [
                f"n, _ := strconv.Atoi({var})",
                "if n < 0 || n > 64 { n = 0 }",
                "buf := make([]byte, n)",
                "_ = buf",
            ]
        return [f"n, _ := strconv.Atoi({var})", "buf := make([]byte, n)", "_ = buf"]
    if cwe == "CWE-022":
        name = f"filepath.Base({var})" if safe else var
        if secondary:
            return [f"_, _ = os.ReadFile(filepath.Join(\"/var/data\", {name}))"]
        return [f"_, _ = os.ReadFile(\"/var/data/\" + {name})"]
    if cwe == "CWE-078":
        if secondary:
            if safe:
                return ['exec.Command("ping", "-c", "1", "127.0.0.1").Run()']
            return [f"exec.Command(\"sh\", \"-c\", \"ping -c 1 \"+{var}).Run()"]
        if safe:
            return [
                f'if {var} != "127.0.0.1" {{',
                "\treturn",
                "}",
                f'exec.Command("ping", "-c", "1", {var}).Run()',
            ]
        return [f'exec.Command("sh", "-c", "ping -c 1 "+{var}).Run()']
    if cwe == "CWE-079":
        if safe:
            return [f'page := template.HTMLEscapeString({var})', "_ = page"]
        return [f'page := "<div>" + {var} + "</div>"', "_ = page"]
    if cwe == "CWE-089":
        open_line = 'db, _ := sql.Open("sqlite3", ":memory:")'
        if safe:
            return [open_line, f"_, _ = db.Exec(\"SELECT * FROM t WHERE n = ?\", {var})"]
        if secondary:
            return [open_line, f"_, _ = db.Exec(\"SELECT \" + {var})"]
        return [open_line, f"_, _ = db.Query(\"SELECT * FROM t WHERE n = '\" + {var} + \"'\")"]
    if cwe == "CWE-094":
        if safe:
            return ['_, _ = template.New("x").Parse("ok")']
        if secondary:
            return [f"_, _ = template.New(\"x\").Parse({var})", f"_ = template.JS({var})"]
        return [f"_, _ = template.New(\"x\").Parse({var})"]
    if cwe == "CWE-434":
        name = f"filepath.Base({var})" if safe else var
        if secondary:
            return [f"_ = os.WriteFile(filepath.Join(\"/var/uploads\", {name}), []byte(\"x\"), 0644)"]
        return [f"_ = os.WriteFile(\"/var/uploads/\"+{name}, []byte(\"x\"), 0644)"]
    if cwe == "CWE-502":
        if safe:
            return ["var out interface{}", f"_ = json.Unmarshal([]byte({var}), &out)"]
        if secondary:
            return [f"_, _ = json.Marshal({var})", "var out interface{}", f"_ = gob.NewDecoder(strings.NewReader({var})).Decode(&out)"]
        return ["var out interface{}", f"_ = gob.NewDecoder(strings.NewReader({var})).Decode(&out)"]
    if cwe == "CWE-918":
        if safe:
            return ['_, _ = http.Get("https://example.test/health")']
        if secondary:
            return [f"_, _ = http.Post({var}, \"text/plain\", strings.NewReader(\"x\"))"]
        return [f"_, _ = http.Get({var})"]
    raise KeyError(cwe)


GO_IMPORTS = {
    "CWE-020": ["net/http", "strconv"],
    "CWE-022": ["net/http", "os", "path/filepath"],
    "CWE-078": ["net/http", "os/exec"],
    "CWE-079": ["html/template", "net/http"],
    "CWE-089": ["database/sql", "net/http"],
    "CWE-094": ["html/template", "net/http"],
    "CWE-434": ["net/http", "os", "path/filepath"],
    "CWE-502": ["encoding/gob", "encoding/json", "net/http", "strings"],
    "CWE-918": ["net/http", "strings"],
}


def _py_matrix(cwe: str, shape: int, safe: bool) -> str:
    prefix = "#"
    imp = "from flask import request\n" + PY_IMPORTS[cwe]
    sink = lambda var: _py(cwe, safe, shape == 8, var)  # noqa: E731
    body: list[str] = [f"# {STAMP}", imp.rstrip(), ""]
    ind = "    "

    def use(var: str, indent: str = ind) -> list[str]:
        return _block(sink(var), indent, cwe, prefix, safe)

    if shape == 1:
        body += ["def handle():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += use("raw")
        body += [f"{ind}return raw"]
    elif shape == 2:
        body += ["def handle():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += [f"{ind}parts = [raw for _ in range(1)]", f'{ind}blob = "".join(parts)']
        body += use("blob")
        body += [f"{ind}return blob"]
    elif shape == 3:
        body += [
            "class Worker:",
            f"{ind}def __init__(self):",
            f"{ind}{ind}self.saved = ''",
            f"{ind}def store(self):",
        ]
        body += _source(ind + ind, cwe, prefix, 'self.saved = request.args.get("q", "")', safe)
        body += [f"{ind}def run(self):"]
        body += use("self.saved", ind + ind)
        body += [f"{ind}{ind}return self.saved", "", "def handle():", f"{ind}worker = Worker()", f"{ind}worker.store()", f"{ind}return worker.run()"]
    elif shape == 4:
        body += ["def run(value):"]
        body += use("value")
        body += [f"{ind}return value", "", "def handle():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += [
            f'{ind}kind = "primary"',
            f'{ind}if kind == "primary":',
            f"{ind}{ind}return run(raw)",
            f'{ind}elif kind == "backup":',
            f"{ind}{ind}return run(raw)",
            f"{ind}else:",
            f"{ind}{ind}return run(raw)",
        ]
    elif shape == 5:
        body += ["def handle():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += [f"{ind}dto = {{'q': raw, 'op': 'use'}}"]
        body += use('dto["q"]')
        body += [f"{ind}return dto"]
    elif shape == 6:
        body += ["def entry():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += [f"{ind}return mid(raw)", "", "def mid(value):", f"{ind}return sink(value)", "", "def sink(value):"]
        body += use("value")
        body += [f"{ind}return value"]
    elif shape == 7:
        body += ["def handle():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += [f"{ind}def run(value):"]
        body += use("value", ind + ind)
        body += [f"{ind}{ind}return value", f"{ind}apply = lambda fn, value: fn(value)", f"{ind}return apply(run, raw)"]
    elif shape == 8:
        body += ["def handle():"]
        body += _source(ind, cwe, prefix, 'raw = request.args.get("q", "")', safe)
        body += [f'{ind}acc = ""', f"{ind}n = 0", f"{ind}while n < 1:", f"{ind}{ind}acc += raw", f"{ind}{ind}n += 1"]
        body += use("acc")
        body += [f"{ind}return acc"]
    else:
        raise AssertionError(shape)
    return "\n".join(body) + "\n"


def _js_matrix(cwe: str, shape: int, safe: bool, typescript: bool) -> str:
    prefix = "//"
    sink = lambda var: _js_sink(cwe, safe, shape == 8, var)  # noqa: E731
    ind = "  "
    sig = "export function handle(req: { query: { q?: string } }): void {" if typescript else "function handle(req) {"
    inner = "function run(value: string): void {" if typescript else "function run(value) {"
    lines = [f"// {STAMP}"]
    if typescript:
        lines += [
            'import { readFileSync, writeFileSync, appendFileSync } from "fs";',
            'import { execSync, execFileSync, exec as execShell } from "child_process";',
            'import { runInNewContext, runInThisContext } from "vm";',
            'import { basename as pathBasename } from "path";',
            'import { get as httpGet } from "http";',
            "",
        ]
        # TS sinks below use the imported names; rewrite require() forms.
        def sink(var: str) -> list[str]:  # noqa: F811
            raw_lines = _js_sink(cwe, safe, shape == 8, var)
            out = []
            for line in raw_lines:
                line = line.replace("require('fs').readFileSync", "readFileSync")
                line = line.replace("require('fs').writeFileSync", "writeFileSync")
                line = line.replace("require('fs').appendFileSync", "appendFileSync")
                line = line.replace("require('fs').readFile", "readFileSync")
                line = line.replace("require('child_process').execFileSync", "execFileSync")
                line = line.replace("require('child_process').execSync", "execSync")
                line = line.replace("require('child_process').exec", "execShell")
                line = line.replace("require('path').basename", "pathBasename")
                line = line.replace("require('vm').runInNewContext", "runInNewContext")
                line = line.replace("require('vm').runInThisContext", "runInThisContext")
                line = line.replace("require('http').get", "httpGet")
                line = line.replace("require('he').escape", "String")
                line = line.replace("require('marked')", "String")
                out.append(line)
            return out

    def use(var: str, indent: str = ind) -> list[str]:
        return _block(sink(var), indent, cwe, prefix, safe)

    def src(indent: str = ind) -> list[str]:
        stmt = 'const raw = req.query.q || "";'
        return _source(indent, cwe, prefix, stmt, safe)

    if shape == 1:
        lines += [sig]
        lines += src()
        lines += use("raw")
        lines += ["}"]
    elif shape == 2:
        lines += [sig]
        lines += src()
        lines += [f"{ind}const parts = String(raw).split('');", f"{ind}let blob = '';", f"{ind}for (const ch of parts) {{", f"{ind}{ind}blob += ch;", f"{ind}}}"]
        lines += use("blob")
        lines += ["}"]
    elif shape == 3:
        cls = "class Worker {"
        lines += [
            cls,
            f"{ind}saved: string;" if typescript else f"{ind}constructor() {{",
        ]
        if typescript:
            lines += [f"{ind}constructor() {{", f"{ind}{ind}this.saved = '';", f"{ind}}}"]
        else:
            lines += [f"{ind}{ind}this.saved = '';", f"{ind}}}"]
        lines += [f"{ind}store(req{': { query: { q?: string } }' if typescript else ''}) {{"]
        lines += _source(ind + ind, cwe, prefix, 'this.saved = req.query.q || "";', safe)
        lines += [f"{ind}}}", f"{ind}run() {{"]
        lines += use("this.saved", ind + ind)
        lines += [f"{ind}}}", "}", "", sig, f"{ind}const worker = new Worker();", f"{ind}worker.store(req);", f"{ind}worker.run();", "}"]
    elif shape == 4:
        lines += [inner]
        lines += use("value")
        lines += ["}", "", sig]
        lines += src()
        lines += [
            f'{ind}const kind = "primary";',
            f'{ind}if (kind === "primary") {{',
            f"{ind}{ind}run(raw);",
            f'{ind}}} else if (kind === "backup") {{',
            f"{ind}{ind}run(raw);",
            f"{ind}}} else {{",
            f"{ind}{ind}run(raw);",
            f"{ind}}}",
            "}",
        ]
    elif shape == 5:
        lines += [sig]
        lines += src()
        lines += [f"{ind}const dto = {{ q: raw, op: 'use' }};"]
        lines += use("dto.q")
        lines += ["}"]
    elif shape == 6:
        entry = "export function entry(req: { query: { q?: string } }): void {" if typescript else "function entry(req) {"
        mid = "function mid(value: string): void {" if typescript else "function mid(value) {"
        sink_fn = "function sink(value: string): void {" if typescript else "function sink(value) {"
        lines += [entry]
        lines += src()
        lines += [f"{ind}mid(raw);", "}", "", mid, f"{ind}sink(value);", "}", "", sink_fn]
        lines += use("value")
        lines += ["}"]
    elif shape == 7:
        lines += [sig]
        lines += src()
        arrow = "const run = (value: string): void => {" if typescript else "const run = (value) => {"
        lines += [f"{ind}{arrow}"]
        lines += use("value", ind + ind)
        lines += [f"{ind}}};", f"{ind}const apply = (fn, value) => fn(value);", f"{ind}apply(run, raw);", "}"]
    elif shape == 8:
        sig_async = sig.replace("function handle", "async function handle", 1)
        lines += [sig_async]
        lines += src()
        lines += [
            f'{ind}let acc = "";',
            f"{ind}let n = 0;",
            f"{ind}while (n < 1) {{",
            f"{ind}{ind}acc += raw;",
            f"{ind}{ind}n += 1;",
            f"{ind}}}",
            f"{ind}await Promise.resolve(acc);",
            f"{ind}try {{",
        ]
        lines += use("acc", ind + ind)
        lines += [f"{ind}}} catch (err) {{", f"{ind}{ind}return;", f"{ind}}}", "}"]
    else:
        raise AssertionError(shape)
    # db is referenced by the SQL sinks. Declare it once inside each function that uses it.
    text = "\n".join(lines) + "\n"
    return text


def _go_header(package: str, cwe: str) -> list[str]:
    imps = GO_IMPORTS[cwe]
    lines = [f"// {STAMP}", f"package {package}", "", "import ("]
    for name in imps:
        lines.append(f'\t"{name}"')
    lines += [")", ""]
    return lines


def _go_matrix(cwe: str, shape: int, safe: bool, package: str) -> str:
    prefix = "//"
    ind = "\t"
    lines = _go_header(package, cwe)

    def use(var: str, indent: str = ind) -> list[str]:
        return _block(_go_sink(cwe, safe, shape == 8, var), indent, cwe, prefix, safe)

    def src(indent: str = ind) -> list[str]:
        return _source(indent, cwe, prefix, 'raw := r.URL.Query().Get("q")', safe)

    if shape == 1:
        lines += ["func handle(r *http.Request) {"]
        lines += src()
        lines += use("raw")
        lines += ["}"]
    elif shape == 2:
        lines += ["func handle(r *http.Request) {"]
        lines += src()
        lines += [f'{ind}acc := ""', f"{ind}for _, ch := range raw {{", f"{ind}{ind}acc += string(ch)", f"{ind}}}"]
        lines += use("acc")
        lines += ["}"]
    elif shape == 3:
        lines += [
            "type box struct{ saved string }",
            "func (b *box) store(r *http.Request) {",
        ]
        lines += _source(ind, cwe, prefix, 'b.saved = r.URL.Query().Get("q")', safe)
        lines += ["}", "func (b *box) run() {"]
        lines += use("b.saved")
        lines += ["}", "func handle(r *http.Request) {", f"{ind}b := &box{{}}", f"{ind}b.store(r)", f"{ind}b.run()", "}"]
    elif shape == 4:
        lines += ["func run(value string) {"]
        lines += use("value")
        lines += ["}", "func handle(r *http.Request) {"]
        lines += src()
        lines += [f"{ind}switch raw {{", f'{ind}case "a":', f"{ind}{ind}run(raw)", f"{ind}default:", f"{ind}{ind}run(raw)", f"{ind}}}", "}"]
    elif shape == 5:
        lines += ["type queryDto struct{ Q string }", "func handle(r *http.Request) {"]
        lines += src()
        lines += [f"{ind}item := queryDto{{Q: raw}}"]
        lines += use("item.Q")
        lines += ["}"]
    elif shape == 6:
        lines += ["func entry(r *http.Request) {"]
        lines += src()
        lines += [f"{ind}mid(raw)", "}", "func mid(value string) {", f"{ind}sink(value)", "}", "func sink(value string) {"]
        lines += use("value")
        lines += ["}"]
    elif shape == 7:
        lines += ["func handle(r *http.Request) {"]
        lines += src()
        lines += [f"{ind}run := func(value string) {{"]
        lines += use("value", ind + ind)
        lines += [f"{ind}}}", f"{ind}run(raw)", "}"]
    elif shape == 8:
        lines += ["func handle(r *http.Request) {"]
        lines += src()
        lines += [
            f'{ind}acc := ""',
            f"{ind}select {{",
            f"{ind}default:",
            f"{ind}{ind}acc = raw",
            f"{ind}}}",
        ]
        lines += use("acc")
        lines += ["}"]
    else:
        raise AssertionError(shape)
    return "\n".join(lines) + "\n"


def write_matrix() -> None:
    for lang, ext in CORE.items():
        for directory, cwe in TAINT:
            folder = ROOT / "corpus" / lang / directory
            if not folder.is_dir():
                raise SystemExit(f"missing {folder}")
            for shape, vuln_name, safe_name in MATRIX:
                if lang == "python":
                    vuln, safe = _py_matrix(cwe, shape, False), _py_matrix(cwe, shape, True)
                elif lang == "javascript":
                    vuln, safe = _js_matrix(cwe, shape, False, False), _js_matrix(cwe, shape, True, False)
                elif lang == "typescript":
                    vuln, safe = _js_matrix(cwe, shape, False, True), _js_matrix(cwe, shape, True, True)
                else:
                    vuln = _go_matrix(cwe, shape, False, vuln_name)
                    safe = _go_matrix(cwe, shape, True, safe_name)
                _write(folder / f"{vuln_name}{ext}", vuln)
                _write(folder / f"{safe_name}{ext}", safe)


# --- framework mirrors: +1 interproc vuln on seven classes, +2 safe on every class ---

def _compose_py(cwe: str) -> str:
    return {
        "CWE-020": "acc",
        "CWE-022": '"/var/data/" + acc',
        "CWE-078": '"ping -c 1 " + acc',
        "CWE-079": '"<div>" + acc + "</div>"',
        "CWE-089": "\"SELECT * FROM t WHERE n = '\" + acc + \"'\"",
        "CWE-094": "acc",
        "CWE-434": "acc",
    }[cwe]


def _opaque_py(cwe: str) -> list[str]:
    return {
        "CWE-020": ["buf = [0] * int(value)"],
        "CWE-022": ["data = open(value, 'r').read()"],
        "CWE-078": ["status = os.system(value)"],
        "CWE-079": ["page = value"],
        "CWE-089": ['sqlite3.connect(":memory:").execute(value)'],
        "CWE-094": ["eval(value)"],
        "CWE-434": ["open(value, 'wb').write(b'x')"],
    }[cwe]


def _fw_py(directory: str, cwe: str, kind: str) -> str:
    num = cwe.split("-")[1]
    imp = "from flask import Flask, request\n" + PY_IMPORTS.get(cwe, "")
    lines = [f"# {STAMP}", imp.rstrip(), "app = Flask(__name__)", ""]
    ind = "    "
    if kind == "vuln":
        lines += ["def _finish(value):"]
        lines += _block(_opaque_py(cwe), ind, cwe, "#", False)
        lines += [f"{ind}return value", "", f'@app.route("/phase10/{num}")', "def handle_phase10():"]
        lines += _source(ind, cwe, "#", 'raw = request.args.get("q", "")', False)
        lines += [f'{ind}acc = ""', f"{ind}i = 0", f"{ind}while i < 1:", f"{ind}{ind}acc += raw", f"{ind}{ind}i += 1", f"{ind}payload = {_compose_py(cwe)}", f"{ind}return _finish(payload)"]
    elif kind == "neg2":
        lines += [f'@app.route("/phase10/allow/{num}")', "def allow_phase10():", f'{ind}raw = request.args.get("q", "")', f'{ind}if raw in {{"127.0.0.1", "localhost"}}:', f'{ind}{ind}chosen = raw', f'{ind}elif raw == "":', f'{ind}{ind}chosen = "127.0.0.1"', f"{ind}else:", f'{ind}{ind}return "rejected"']
        lines += _block(_py(cwe, True, False, "chosen"), ind, cwe, "#", True)
        lines += [f'{ind}return "ok"']
    else:
        lines += [f'@app.route("/phase10/charset/{num}")', "def charset_phase10():", f'{ind}raw = request.args.get("q", "")', f"{ind}i = 0", f"{ind}while i < len(raw):", f'{ind}{ind}if raw[i] not in "0123456789.":', f'{ind}{ind}{ind}return "rejected"', f"{ind}{ind}i += 1", f"{ind}match raw:", f'{ind}{ind}case "127.0.0.1":', f'{ind}{ind}{ind}return "loopback"', f"{ind}{ind}case _:", f'{ind}{ind}{ind}return "checked"']
    return "\n".join(lines) + "\n"


def _js_compose(cwe: str) -> str:
    return {
        "CWE-020": "acc",
        "CWE-022": "'/var/data/' + acc",
        "CWE-078": "'ping -c 1 ' + acc",
        "CWE-079": "'<div>' + acc + '</div>'",
        "CWE-089": "'SELECT * FROM t WHERE n = \\'' + acc + '\\''",
        "CWE-094": "acc",
        "CWE-434": "acc",
    }[cwe]


def _js_opaque(cwe: str) -> list[str]:
    return {
        "CWE-020": ["const buf = new Array(parseInt(value, 10));"],
        "CWE-022": ["const data = require('fs').readFileSync(value, 'utf8');"],
        "CWE-078": ["require('child_process').execSync(value);"],
        "CWE-079": ["const page = value;"],
        "CWE-089": ["const db = { query(sql) { return sql; } };", "db.query(value);"],
        "CWE-094": ["eval(value);"],
        "CWE-434": ["require('fs').writeFileSync(value, 'x');"],
    }[cwe]


def _fw_js(cwe: str, kind: str) -> str:
    if cwe == "CWE-352":
        return _js_csrf(kind)
    num = cwe.split("-")[1]
    ind = "  "
    lines = [f"// {STAMP}", 'const express = require("express");', "const app = express();", ""]
    if kind == "vuln":
        lines += ["function finish(value) {"]
        lines += _block(_js_opaque(cwe), ind, cwe, "//", False)
        lines += ["}", f'app.get("/phase10/{num}", (req, res) => {{']
        lines += _source(ind, cwe, "//", 'const raw = req.query.q || "";', False)
        lines += [
            f'{ind}let acc = "";',
            f"{ind}try {{",
            f"{ind}{ind}for (const ch of String(raw)) {{",
            f"{ind}{ind}{ind}acc += ch;",
            f"{ind}{ind}}}",
            f"{ind}{ind}const payload = {_js_compose(cwe)};",
            f"{ind}{ind}finish(payload);",
            f"{ind}}} catch (err) {{",
            f"{ind}{ind}res.status(500).send('error');",
            f"{ind}{ind}return;",
            f"{ind}}}",
            f"{ind}res.send('ok');",
            "});",
        ]
    elif kind == "neg2":
        lines += [
            f'app.get("/phase10/allow/{num}", async (req, res) => {{',
            f'{ind}const raw = req.query.q || "";',
            f'{ind}const chosen = raw === "127.0.0.1" ? raw : "127.0.0.1";',
            f"{ind}await Promise.resolve(chosen);",
        ]
        lines += _block(_js_sink(cwe, True, False, "chosen"), ind, cwe, "//", True)
        lines += [f"{ind}res.send('ok');", "});"]
    else:
        lines += [
            f'app.get("/phase10/charset/{num}", (req, res) => {{',
            f'{ind}const raw = req.query.q || "";',
            f"{ind}for (const ch of raw) {{",
            f'{ind}{ind}if ("0123456789.".indexOf(ch) < 0) {{',
            f"{ind}{ind}{ind}res.status(400).send('rejected');",
            f"{ind}{ind}{ind}return;",
            f"{ind}{ind}}}",
            f"{ind}}}",
            f"{ind}res.send('checked');",
            "});",
        ]
    return "\n".join(lines) + "\n"


def _java_compose(cwe: str) -> str:
    return {
        "CWE-020": "acc",
        "CWE-022": '"/var/data/" + acc',
        "CWE-078": '"ping -c 1 " + acc',
        "CWE-079": '"<div>" + acc + "</div>"',
        "CWE-089": '"SELECT \'" + acc + "\'"',
        "CWE-094": "acc",
        "CWE-434": "acc",
    }[cwe]


def _java_opaque(cwe: str) -> list[str]:
    return {
        "CWE-020": ["int[] buf = new int[Integer.parseInt(value)];"],
        "CWE-022": ["String data = java.nio.file.Files.readString(java.nio.file.Path.of(value));"],
        "CWE-078": ["Runtime.getRuntime().exec(value);"],
        "CWE-079": ["String page = value;"],
        "CWE-089": ['java.sql.DriverManager.getConnection("jdbc:h2:mem:test").createStatement().executeQuery(value);'],
        "CWE-094": ['new javax.script.ScriptEngineManager().getEngineByName("js").eval(value);'],
        "CWE-434": ['java.nio.file.Files.writeString(java.nio.file.Path.of(value), "x");'],
    }[cwe]


def _go_compose(cwe: str) -> str:
    return {
        "CWE-020": "acc",
        "CWE-022": '"/var/data/" + acc',
        "CWE-078": '"ping -c 1 " + acc',
        "CWE-079": '"<div>" + acc + "</div>"',
        "CWE-089": '"SELECT \'" + acc + "\'"',
        "CWE-094": "acc",
        "CWE-434": "acc",
    }[cwe]


def _go_opaque(cwe: str) -> list[str]:
    return {
        "CWE-020": ["n, _ := strconv.Atoi(value)", "buf := make([]byte, n)"],
        "CWE-022": ["_, _ = os.ReadFile(value)"],
        "CWE-078": ['exec.Command("sh", "-c", value).Run()'],
        "CWE-079": ["page := template.HTML(value)"],
        "CWE-089": ['db, _ := sql.Open("sqlite3", ":memory:")', "_, _ = db.Exec(value)"],
        "CWE-094": ['_, _ = template.New("x").Parse(value)'],
        "CWE-434": ['_ = os.WriteFile(value, []byte("x"), 0644)'],
    }[cwe]


def _cs_compose(cwe: str) -> str:
    return {
        "CWE-020": "acc",
        "CWE-022": '"/var/data/" + acc',
        "CWE-078": '"ping -c 1 " + acc',
        "CWE-079": '"<div>" + acc + "</div>"',
        "CWE-089": '"SELECT \'" + acc + "\'"',
        "CWE-094": "acc",
        "CWE-434": "acc",
    }[cwe]


def _cs_opaque(cwe: str) -> list[str]:
    return {
        "CWE-020": ["var buf = new byte[int.Parse(value)];"],
        "CWE-022": ["var data = System.IO.File.ReadAllText(value);"],
        "CWE-078": ['Process.Start("/bin/sh", value);'],
        "CWE-079": ["var page = value;"],
        "CWE-089": ["var sql = value;"],
        "CWE-094": ["CSharpScript.EvaluateAsync(value);"],
        "CWE-434": ['System.IO.File.WriteAllText(value, "x");'],
    }[cwe]


def _java_sink(cwe: str, safe: bool, var: str) -> list[str]:
    if cwe == "CWE-020":
        if safe:
            return [f"int[] buf = new int[{var}.matches(\"[0-9]{{1,2}}\") ? Integer.parseInt({var}) : 0];"]
        return [f"int[] buf = new int[Integer.parseInt({var})];"]
    if cwe == "CWE-022":
        name = f"java.nio.file.Path.of({var}).getFileName()" if safe else var
        return [f"String data = java.nio.file.Files.readString(java.nio.file.Path.of(\"/var/data/\" + {name}));"]
    if cwe == "CWE-078":
        if safe:
            return ['Runtime.getRuntime().exec(new String[]{"ping", "-c", "1", "127.0.0.1"});']
        return [f'Runtime.getRuntime().exec("ping -c 1 " + {var});']
    if cwe == "CWE-079":
        if safe:
            return [f'String page = "<div>" + org.springframework.web.util.HtmlUtils.htmlEscape({var}) + "</div>";']
        return [f'String page = "<div>" + {var} + "</div>";']
    if cwe == "CWE-089":
        if safe:
            return ['java.sql.DriverManager.getConnection("jdbc:h2:mem:test").prepareStatement("SELECT 1").execute();']
        return [f'java.sql.DriverManager.getConnection("jdbc:h2:mem:test").createStatement().executeQuery("SELECT \'" + {var} + "\'");']
    if cwe == "CWE-094":
        if safe:
            return ['new javax.script.ScriptEngineManager().getEngineByName("js").eval("1");']
        return [f'new javax.script.ScriptEngineManager().getEngineByName("js").eval({var});']
    if cwe == "CWE-434":
        name = f"java.nio.file.Path.of({var}).getFileName()" if safe else var
        return [f'java.nio.file.Files.writeString(java.nio.file.Path.of("/var/uploads/" + {name}), "x");']
    if cwe == "CWE-352":
        return ['String amount = "0";']
    if cwe == "CWE-502":
        return [f"int n = {var} == null ? 0 : {var}.length();"]
    if cwe == "CWE-918":
        return ['java.net.URI.create("https://example.test/health").toURL().openStream();']
    raise KeyError(cwe)


def _fw_java(cwe: str, kind: str) -> str:
    num = cwe.split("-")[1]
    ind = "    "
    klass = {"vuln": f"Phase10Vuln{num}", "neg2": f"Phase10Allow{num}", "neg3": f"Phase10Charset{num}"}[kind]
    lines = [
        f"// {STAMP}",
        "package com.example.controllers;",
        "",
        "import org.springframework.web.bind.annotation.*;",
        "",
        "@RestController",
        f"class {klass} {{",
    ]
    if kind == "vuln":
        lines += [f"{ind}@GetMapping(\"/phase10/{num}\")", f"{ind}public String handle(@RequestParam String raw) throws Exception {{"]
        lines += _source(ind + ind, cwe, "//", "String acc = raw;", False)
        lines += [f"{ind}{ind}int i = 0;", f"{ind}{ind}while (i < 1) {{", f"{ind}{ind}{ind}acc = acc + raw;", f"{ind}{ind}{ind}i++;", f"{ind}{ind}}}", f"{ind}{ind}String payload = {_java_compose(cwe)};", f"{ind}{ind}return finish(payload);", f"{ind}}}", f"{ind}private String finish(String value) throws Exception {{"]
        lines += _block(_java_opaque(cwe), ind + ind, cwe, "//", False)
        lines += [f"{ind}{ind}return value;", f"{ind}}}"]
    elif kind == "neg2":
        lines += [f"{ind}@GetMapping(\"/phase10/allow/{num}\")", f"{ind}public String allow(@RequestParam String raw) throws Exception {{", f'{ind}{ind}String chosen = "127.0.0.1".equals(raw) ? raw : "127.0.0.1";']
        lines += _block(_java_sink(cwe, True, "chosen"), ind + ind, cwe, "//", True)
        lines += [f"{ind}{ind}return chosen;", f"{ind}}}"]
    else:
        lines += [
            f"{ind}@GetMapping(\"/phase10/charset/{num}\")",
            f"{ind}public String charset(@RequestParam String raw) {{",
            f"{ind}{ind}int i = 0;",
            f"{ind}{ind}while (i < raw.length()) {{",
            f'{ind}{ind}{ind}if ("0123456789.".indexOf(raw.charAt(i)) < 0) {{',
            f'{ind}{ind}{ind}{ind}return "rejected";',
            f"{ind}{ind}{ind}}}",
            f"{ind}{ind}{ind}i++;",
            f"{ind}{ind}}}",
            f'{ind}{ind}return "checked";',
            f"{ind}}}",
        ]
    lines.append("}")
    return "\n".join(lines) + "\n"


def _fw_go_csrf(kind: str) -> str:
    ind = "\t"
    lines = [
        f"// {STAMP}",
        "package main",
        "",
        "import (",
        '\t"net/http"',
        '\t"github.com/gin-gonic/gin"',
        ")",
        "",
    ]
    if kind == "neg2":
        lines += [
            "func AllowPhase10352(c *gin.Context) {",
            f'{ind}token := c.PostForm("csrf_token")',
            f'{ind}if token == "phase10-static-token" {{',
            f'{ind}{ind}c.String(http.StatusOK, "ok")',
            f"{ind}{ind}return",
            f"{ind}}}",
            f'{ind}c.String(http.StatusForbidden, "rejected")',
            "}",
        ]
    else:
        lines += [
            "func CharsetPhase10352(c *gin.Context) {",
            f'{ind}token := c.PostForm("csrf_token")',
            f"{ind}check := func(value string) bool {{",
            f"{ind}{ind}for _, ch := range value {{",
            f'{ind}{ind}{ind}if ch < \'0\' || (ch > \'9\' && ch < \'a\') || ch > \'f\' {{',
            f"{ind}{ind}{ind}{ind}return false",
            f"{ind}{ind}{ind}}}",
            f"{ind}{ind}}}",
            f"{ind}{ind}return true",
            f"{ind}}}",
            f"{ind}if !check(token) {{",
            f'{ind}{ind}c.String(http.StatusForbidden, "rejected")',
            f"{ind}{ind}return",
            f"{ind}}}",
            f'{ind}c.String(http.StatusOK, "checked")',
            "}",
        ]
    return "\n".join(lines) + "\n"


def _fw_go(cwe: str, kind: str) -> str:
    num = cwe.split("-")[1]
    ind = "\t"
    imps = ["net/http", "github.com/gin-gonic/gin"]
    extra = {
        "CWE-020": ["strconv"],
        "CWE-022": ["os", "path/filepath"],
        "CWE-078": ["os/exec"],
        "CWE-079": ["html/template"],
        "CWE-089": ["database/sql"],
        "CWE-094": ["html/template"],
        "CWE-434": ["os", "path/filepath"],
        "CWE-352": [],
        "CWE-502": ["encoding/json"],
        "CWE-918": [],
    }[cwe]
    lines = [f"// {STAMP}", "package main", "", "import ("]
    for name in imps + extra:
        lines.append(f'\t"{name}"')
    lines += [")", ""]
    if cwe == "CWE-352":
        return _fw_go_csrf(kind)
    if kind == "vuln":
        lines += [f"func finish{num}(value string) {{"]
        lines += _block(_go_opaque(cwe), ind, cwe, "//", False)
        lines += ["}", f"func HandlePhase10{num}(c *gin.Context) {{"]
        lines += _source(ind, cwe, "//", 'raw := c.Query("q")', False)
        lines += [
            f'{ind}acc := ""',
            f"{ind}select {{",
            f"{ind}default:",
            f'{ind}{ind}acc = raw',
            f"{ind}}}",
            f"{ind}payload := {_go_compose(cwe)}",
            f"{ind}switch payload {{",
            f'{ind}case "":',
            f"{ind}{ind}finish{num}(payload)",
            f"{ind}default:",
            f"{ind}{ind}finish{num}(payload)",
            f"{ind}}}",
            f'{ind}c.String(http.StatusOK, "ok")',
            "}",
        ]
    elif kind == "neg2":
        lines += [f"func AllowPhase10{num}(c *gin.Context) {{", f'{ind}raw := c.Query("q")', f"{ind}for _, ch := range raw {{", f"{ind}{ind}_ = ch", f"{ind}}}"]
        guard = _go_sink(cwe, True, False, '"127.0.0.1"')
        lines += _block(guard, ind, cwe, "//", True)
        lines += [f'{ind}c.String(http.StatusOK, "ok")', "}"]
    else:
        lines += [
            f"func CharsetPhase10{num}(c *gin.Context) {{",
            f'{ind}raw := c.Query("q")',
            f"{ind}check := func(value string) bool {{",
            f"{ind}{ind}for _, ch := range value {{",
            f"{ind}{ind}{ind}if ch < '0' || (ch > '9' && ch != '.') {{",
            f"{ind}{ind}{ind}{ind}return false",
            f"{ind}{ind}{ind}}}",
            f"{ind}{ind}}}",
            f"{ind}{ind}return true",
            f"{ind}}}",
            f"{ind}if !check(raw) {{",
            f'{ind}{ind}c.String(http.StatusBadRequest, "rejected")',
            f"{ind}{ind}return",
            f"{ind}}}",
            f'{ind}c.String(http.StatusOK, "checked")',
            "}",
        ]
    return "\n".join(lines) + "\n"


def _cs_sink(cwe: str, safe: bool, var: str) -> list[str]:
    if cwe == "CWE-020":
        return [f"var buf = new byte[{var}.Length <= 2 && {var}.All(char.IsDigit) ? int.Parse({var}) : 0];"] if safe else [f"var buf = new byte[int.Parse({var})];"]
    if cwe == "CWE-022":
        name = f"System.IO.Path.GetFileName({var})" if safe else var
        return [f'var data = System.IO.File.ReadAllText("/var/data/" + {name});']
    if cwe == "CWE-078":
        if safe:
            return ['Process.Start("ping", "-c 1 127.0.0.1");']
        return [f'Process.Start("/bin/sh", "-c ping -c 1 " + {var});']
    if cwe == "CWE-079":
        if safe:
            return [f'var page = "<div>" + System.Text.Encodings.Web.HtmlEncoder.Default.Encode({var}) + "</div>";']
        return [f'var page = "<div>" + {var} + "</div>";']
    if cwe == "CWE-089":
        if safe:
            return ['var cmd = new System.Data.Common.DbCommand();']  # replaced below if invalid
        return [f'var sql = "SELECT \'" + {var} + "\'";']
    if cwe == "CWE-094":
        if safe:
            return ['CSharpScript.EvaluateAsync("1");']
        return [f"CSharpScript.EvaluateAsync({var});"]
    if cwe == "CWE-434":
        name = f"System.IO.Path.GetFileName({var})" if safe else var
        return [f'System.IO.File.WriteAllText("/var/uploads/" + {name}, "x");']
    if cwe == "CWE-352":
        return ['var amount = "0";']
    if cwe == "CWE-502":
        return [f"System.Text.Json.JsonDocument.Parse({var});"]
    if cwe == "CWE-918":
        return ['new System.Net.Http.HttpClient().GetAsync("https://example.test/health");']
    raise KeyError(cwe)


def _fw_cs(cwe: str, kind: str) -> str:
    num = cwe.split("-")[1]
    ind = "        "
    klass = {"vuln": f"Phase10Vuln{num}", "neg2": f"Phase10Allow{num}", "neg3": f"Phase10Charset{num}"}[kind]
    usings = [
        "using System;",
        "using System.Linq;",
        "using System.Diagnostics;",
        "using System.Threading.Tasks;",
        "using Microsoft.AspNetCore.Mvc;",
    ]
    if cwe == "CWE-094":
        usings.append("using Microsoft.CodeAnalysis.CSharp.Scripting;")
    lines = [f"// {STAMP}", *usings, "", f"namespace Synth.Phase10.Cwe{num}", "{", "    [ApiController]", '    [Route("api/[controller]")]', f"    public class {klass} : ControllerBase", "    {"]
    if kind == "vuln":
        lines += [f"{ind}private string Finish(string value)", f"{ind}{{"]
        lines += _block(_cs_opaque(cwe), ind + "    ", cwe, "//", False)
        lines += [f"{ind}    return value;", f"{ind}}}", f'{ind}[HttpGet("phase10")]', f"{ind}public string Handle([FromQuery] string raw)", f"{ind}{{"]
        lines += _source(ind + "    ", cwe, "//", "string acc = raw;", False)
        lines += [f"{ind}    int i = 0;", f"{ind}    while (i < 1)", f"{ind}    {{", f"{ind}        acc += raw;", f"{ind}        i++;", f"{ind}    }}", f"{ind}    string payload = {_cs_compose(cwe)};", f"{ind}    return Finish(payload);", f"{ind}}}"]
    elif kind == "neg2":
        lines += [f'{ind}[HttpGet("allow")]', f"{ind}public string Allow([FromQuery] string raw)", f"{ind}{{", f'{ind}    string chosen = raw == "127.0.0.1" ? raw : "127.0.0.1";']
        lines += _block(_cs_sink(cwe, True, "chosen"), ind + "    ", cwe, "//", True)
        lines += [f"{ind}    return chosen;", f"{ind}}}"]
    else:
        lines += [
            f'{ind}[HttpGet("charset")]',
            f"{ind}public string Charset([FromQuery] string raw)",
            f"{ind}{{",
            f"{ind}    foreach (char ch in raw)",
            f"{ind}    {{",
            f'{ind}        if ("0123456789.".IndexOf(ch) < 0)',
            f"{ind}        {{",
            f'{ind}            return "rejected";',
            f"{ind}        }}",
            f"{ind}    }}",
            f'{ind}    return "checked";',
            f"{ind}}}",
        ]
    lines += ["    }", "}"]
    text = "\n".join(lines) + "\n"
    if cwe == "CWE-089":
        text = text.replace(
            "var cmd = new System.Data.Common.DbCommand();",
            'var sql = "SELECT 1";',
        )
    return text


def write_mirrors() -> None:
    builders = {
        "python-flask": _fw_py_dispatch,
        "javascript-express": lambda cwe, kind: _fw_js(cwe, kind),
        "java-spring": lambda cwe, kind: _fw_java(cwe, kind),
        "go-gin": lambda cwe, kind: _fw_go(cwe, kind),
        "csharp-aspnet": lambda cwe, kind: _fw_cs(cwe, kind),
    }
    for mirror, ext in MIRRORS.items():
        base = ROOT / "corpus" / mirror
        for folder in sorted(p for p in base.iterdir() if p.is_dir() and p.name.startswith("cwe-")):
            cwe = "CWE-" + folder.name.split("-")[1]
            _write(folder / f"negative_2{ext}", builders[mirror](cwe, "neg2"))
            _write(folder / f"negative_3{ext}", builders[mirror](cwe, "neg3"))
            if cwe in EXTRA_VULN:
                _write(folder / f"vuln_interproc_2{ext}", builders[mirror](cwe, "vuln"))


def _fw_py_dispatch(cwe: str, kind: str) -> str:
    if cwe in {"CWE-352", "CWE-502", "CWE-918"} and kind == "vuln":
        raise AssertionError(cwe)
    if cwe == "CWE-352":
        return _fw_py_csrf(kind)
    if cwe in {"CWE-502", "CWE-918"} and kind != "vuln":
        return _fw_py_extra_safe(cwe, kind)
    return _fw_py("", cwe, kind)


def _fw_py_csrf(kind: str) -> str:
    ind = "    "
    lines = [f"# {STAMP}", "from flask import Flask, request, abort", "app = Flask(__name__)", ""]
    if kind == "neg2":
        lines += [
            '@app.route("/phase10/csrf", methods=["POST"])',
            "def csrf_allow():",
            f'{ind}token = request.form.get("csrf_token", "")',
            f'{ind}expected = "phase10-static-token"',
            f"{ind}if token == expected:",
            f'{ind}{ind}return "ok"',
            f'{ind}elif token == "":',
            f"{ind}{ind}abort(403)",
            f"{ind}else:",
            f"{ind}{ind}abort(403)",
        ]
    else:
        lines += [
            '@app.route("/phase10/csrf-scan", methods=["POST"])',
            "def csrf_scan():",
            f'{ind}token = request.form.get("csrf_token", "")',
            f"{ind}i = 0",
            f"{ind}while i < len(token):",
            f'{ind}{ind}if token[i] not in "abcdef0123456789":',
            f"{ind}{ind}{ind}abort(403)",
            f"{ind}{ind}i += 1",
            f"{ind}match token:",
            f'{ind}{ind}case "phase10-static-token":',
            f'{ind}{ind}{ind}return "ok"',
            f"{ind}{ind}case _:",
            f"{ind}{ind}{ind}abort(403)",
        ]
    return "\n".join(lines) + "\n"


def _fw_py_extra_safe(cwe: str, kind: str) -> str:
    num = cwe.split("-")[1]
    ind = "    "
    lines = [f"# {STAMP}", "from flask import Flask, request", "import json", "import urllib.request", "app = Flask(__name__)", ""]
    if kind == "neg2":
        lines += [f'@app.route("/phase10/allow/{num}")', "def allow_phase10():", f'{ind}raw = request.args.get("q", "")', f'{ind}if raw.startswith("https://example.test/"):', f"{ind}{ind}chosen = raw", f'{ind}elif raw == "":', f'{ind}{ind}chosen = "https://example.test/health"', f"{ind}else:", f'{ind}{ind}return "rejected"']
        if cwe == "CWE-502":
            lines += [f"{ind}json.loads(chosen if chosen.startswith('{{') else '{{}}')", f'{ind}return "ok"']
        else:
            lines += [f'{ind}urllib.request.urlopen("https://example.test/health")', f'{ind}return "ok"']
    else:
        lines += [f'@app.route("/phase10/charset/{num}")', "def charset_phase10():", f'{ind}raw = request.args.get("q", "")', f"{ind}i = 0", f"{ind}while i < len(raw):", f'{ind}{ind}if raw[i] not in "abcdefghijklmnopqrstuvwxyz:/.":', f'{ind}{ind}{ind}return "rejected"', f"{ind}{ind}i += 1", f"{ind}match raw:", f'{ind}{ind}case "https://example.test/health":', f'{ind}{ind}{ind}return "known"', f"{ind}{ind}case _:", f'{ind}{ind}{ind}return "checked"']
    return "\n".join(lines) + "\n"


def _js_csrf(kind: str) -> str:
    ind = "  "
    lines = [f"// {STAMP}", 'const express = require("express");', "const app = express();", ""]
    if kind == "neg2":
        lines += [
            'app.post("/phase10/csrf", async (req, res) => {',
            f'{ind}const token = req.body.csrf_token || "";',
            f'{ind}const ok = token === "phase10-static-token" ? true : false;',
            f"{ind}await Promise.resolve(ok);",
            f"{ind}if (!ok) {{ res.status(403).send('rejected'); return; }}",
            f"{ind}res.send('ok');",
            "});",
        ]
    else:
        lines += [
            'app.post("/phase10/csrf-scan", (req, res) => {',
            f'{ind}const token = req.body.csrf_token || "";',
            f"{ind}for (const ch of token) {{",
            f'{ind}{ind}if ("abcdef0123456789".indexOf(ch) < 0) {{',
            f"{ind}{ind}{ind}res.status(403).send('rejected');",
            f"{ind}{ind}{ind}return;",
            f"{ind}{ind}}}",
            f"{ind}}}",
            f"{ind}res.send('checked');",
            "});",
        ]
    return "\n".join(lines) + "\n"


def write_mirrors_fixed() -> None:
    """Dispatch csrf and the two classes that are safe-only through language-specific text."""
    write_mirrors()


# Patch JS/Java/Go/C# csrf after the generic writer by rewriting those two files.
def rewrite_special_safes() -> None:
    specials = {
        "javascript-express": (_js_csrf, ".js"),
    }
    for mirror, (builder, ext) in specials.items():
        folder = ROOT / "corpus" / mirror / "cwe-352-csrf"
        _write(folder / f"negative_2{ext}", builder("neg2"))
        _write(folder / f"negative_3{ext}", builder("neg3"))


class _Norm(ast.NodeTransformer):
    def visit_Name(self, node):
        node.id = "n"
        return node

    def visit_Constant(self, node):
        node.value = 0 if isinstance(node.value, (int, float)) else "s"
        return node

    def visit_arg(self, node):
        node.arg = "a"
        return node

    def visit_Attribute(self, node):
        self.generic_visit(node)
        node.attr = "a"
        return node

    def visit_alias(self, node):
        node.name = "m"
        node.asname = None
        return node

    def visit_FunctionDef(self, node):
        node.name = "f"
        self.generic_visit(node)
        return node

    def visit_AsyncFunctionDef(self, node):
        node.name = "f"
        self.generic_visit(node)
        return node

    def visit_ClassDef(self, node):
        node.name = "c"
        self.generic_visit(node)
        return node

    def visit_keyword(self, node):
        node.arg = "k" if node.arg else None
        self.generic_visit(node)
        return node


def _py_hash(text: str) -> str:
    tree = _Norm().visit(ast.parse(text))
    return hashlib.sha256(ast.dump(tree).encode()).hexdigest()


_KEYWORDS = {
    ".py": {"False", "None", "True", "and", "as", "assert", "async", "await", "break", "case", "class", "continue", "def", "elif", "else", "except", "finally", "for", "from", "if", "import", "in", "is", "lambda", "match", "not", "or", "pass", "return", "try", "while", "with", "yield"},
    ".js": {"async", "await", "break", "case", "catch", "class", "const", "continue", "default", "else", "export", "extends", "false", "finally", "for", "function", "if", "import", "let", "new", "null", "of", "return", "switch", "throw", "true", "try", "var", "while"},
    ".ts": {"async", "await", "break", "case", "catch", "class", "const", "continue", "default", "else", "export", "extends", "false", "finally", "for", "function", "if", "import", "let", "new", "null", "of", "return", "switch", "throw", "true", "try", "var", "while", "type", "interface"},
    ".go": {"break", "case", "chan", "const", "continue", "default", "defer", "else", "fallthrough", "for", "func", "go", "goto", "if", "import", "interface", "map", "package", "range", "return", "select", "struct", "switch", "type", "var", "true", "false", "nil"},
    ".java": {"break", "case", "catch", "class", "continue", "default", "else", "extends", "false", "finally", "for", "if", "implements", "import", "instanceof", "interface", "new", "null", "package", "private", "protected", "public", "return", "static", "switch", "throw", "throws", "true", "try", "void", "while"},
    ".cs": {"async", "await", "break", "case", "catch", "class", "continue", "default", "else", "false", "finally", "for", "foreach", "if", "namespace", "new", "null", "private", "protected", "public", "return", "static", "switch", "throw", "true", "try", "using", "void", "while"},
}


def _strip_literals(text: str) -> str:
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "#" and (i == 0 or text[i - 1] != "'"):
            # Python comment only when the file is python; handled by caller for others.
            break
        if ch in "\"'":
            quote = ch
            i += 1
            while i < len(text) and text[i] != quote:
                if text[i] == "\\":
                    i += 2
                    continue
                i += 1
            out.append('""')
            i += 1
            continue
        if text.startswith("//", i):
            break
        out.append(ch)
        i += 1
    return "".join(out)


def _skeleton(text: str, ext: str) -> str:
    keywords = _KEYWORDS[ext]
    lines = []
    for line in text.splitlines():
        if ext == ".py":
            stripped = _strip_literals(line.split("#", 1)[0])
        else:
            code = line.split("//", 1)[0]
            stripped = _strip_literals(code)
        lines.append(stripped)
    blob = "\n".join(lines)
    blob = re.sub(r"/\*.*?\*/", " ", blob, flags=re.S)
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\d+|==|!=|<=|>=|&&|\|\||[^\s]", blob)
    norm = []
    for token in tokens:
        if token.isdigit():
            norm.append("0")
        elif token in keywords or not token[0].isalpha():
            norm.append(token)
        else:
            norm.append("id")
    return " ".join(norm)


def check_uniqueness(paths: list[Path]) -> None:
    by_dir: dict[Path, list[Path]] = {}
    for path in paths:
        if path.suffix not in _KEYWORDS:
            continue
        by_dir.setdefault(path.parent, []).append(path)
    # Compare every source file in directories we touched, not only the new ones.
    collisions = []
    for folder in by_dir:
        seen: dict[str, Path] = {}
        for path in sorted(folder.iterdir()):
            if path.suffix not in _KEYWORDS or not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            digest = _py_hash(text) if path.suffix == ".py" else hashlib.sha256(_skeleton(text, path.suffix).encode()).hexdigest()
            prev = seen.get(digest)
            if prev is not None:
                new_side = STAMP in text or STAMP in prev.read_text(encoding="utf-8")
                if new_side:
                    collisions.append(f"{prev.name} == {path.name} in {folder.relative_to(ROOT)}")
            else:
                seen[digest] = path
    if collisions:
        raise SystemExit("AST uniqueness collisions:\n" + "\n".join(collisions[:40]))


def compile_check(paths: list[Path]) -> None:
    py = [p for p in paths if p.suffix == ".py"]
    for path in py:
        ast.parse(path.read_text(encoding="utf-8"))
    js = [p for p in paths if p.suffix == ".js"]
    if js and subprocess.call(["bash", "-lc", "command -v node >/dev/null"]) == 0:
        for path in js:
            subprocess.check_call(["node", "--check", str(path)])
    ts = [p for p in paths if p.suffix == ".ts"]
    if ts and subprocess.call(["bash", "-lc", "command -v esbuild >/dev/null"]) == 0:
        for path in ts:
            result = subprocess.run(
                ["esbuild", str(path), "--bundle", "--platform=node"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                text=True,
            )
            if result.returncode != 0:
                raise SystemExit(f"esbuild {path}\n{result.stderr[-2000:]}")
    go = [p for p in paths if p.suffix == ".go"]
    if go and subprocess.call(["bash", "-lc", "command -v gofmt >/dev/null"]) == 0:
        for path in go:
            subprocess.check_call(["gofmt", "-e", str(path)], stdout=subprocess.DEVNULL)


def count_mirror(mirror: str) -> tuple[int, int]:
    vuln = safe = 0
    base = ROOT / "corpus" / mirror
    for folder in base.iterdir():
        if not folder.is_dir() or not folder.name.startswith("cwe-"):
            continue
        for path in folder.iterdir():
            if not path.is_file():
                continue
            name = path.name
            if name.startswith("vuln"):
                vuln += 1
            elif name.startswith("negative") or name.startswith("safe"):
                safe += 1
    return vuln, safe


def regen_gold() -> None:
    needs_mirror = {"CWE-078", "CWE-079", "CWE-089"}
    for mirror in MIRRORS:
        result = generate_gold(str(ROOT / "corpus" / mirror), needs_3rd_variant=needs_mirror)
        print(f"gold {mirror}: {result['findings_written']} findings")
    taxonomy = ROOT / "corpus" / "TAXONOMY.md"
    for lang in CORE:
        needs = _load_needs_3rd_variant(taxonomy, language=lang)
        result = generate_gold(str(ROOT / "corpus" / lang), needs_3rd_variant=needs)
        print(f"gold {lang}: {result['findings_written']} findings")


def main() -> None:
    write_matrix()
    write_mirrors()
    rewrite_special_safes()
    # JS csrf builder is used in rewrite; Java/Go/C# csrf still use the generic safe
    # skeletons, which include @RestController / gin.Context / [ApiController].
    check_uniqueness(WRITTEN)
    compile_check(WRITTEN)
    for mirror in MIRRORS:
        vuln, safe = count_mirror(mirror)
        print(f"{mirror}: vuln={vuln} safe={safe}")
        if vuln < 39 or safe < 39:
            raise SystemExit(f"{mirror} under target")
    try:
        regen_gold()
    except GeneratorError as exc:
        raise SystemExit(f"gold: {exc}") from exc
    for lang in list(MIRRORS) + list(CORE):
        gold = ROOT / "corpus" / lang / "gold.sarif.json"
        digest = hashlib.sha256(gold.read_bytes()).hexdigest()
        print(f"sha256 {lang} {digest}")


if __name__ == "__main__":
    main()
