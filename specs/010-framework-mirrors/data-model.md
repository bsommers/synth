# Data Model: Framework-Annotated Corpus Mirrors

## 1. Supported Framework Ecosystems

| Mirror Directory | Base Language | Web Framework | Source Decorator / Signature | Tainted Extractors |
|---|---|---|---|---|
| `corpus/python-flask/` | Python | Flask | `@app.route(...)` | `request.args.get()`, `request.form.get()`, `request.json` |
| `corpus/javascript-express/` | JavaScript | Express | `app.get(...)`, `router.post(...)` | `req.query`, `req.body`, `req.params` |
| `corpus/java-spring/` | Java | Spring Boot | `@RestController`, `@GetMapping` | `@RequestParam`, `@RequestBody`, `@PathVariable` |
| `corpus/go-gin/` | Go | Gin | `router.GET(...)`, `router.POST(...)` | `c.Query()`, `c.PostForm()`, `c.Param()` |

## 2. Applicable Web & Flow-Bearing Weakness Classes (10 per framework)

1. `cwe-020-improper-input-validation`: Unvalidated HTTP query/form parameter.
2. `cwe-022-path-traversal`: File download/read from request path parameter.
3. `cwe-078-os-command-injection`: Shell execution from request parameter.
4. `cwe-079-cross-site-scripting`: Unescaped reflection of request data in HTTP response body/template.
5. `cwe-089-sql-injection`: Dynamic query string concatenation from request parameter.
6. `cwe-094-code-injection`: Dynamic eval / template expression execution from request parameter.
7. `cwe-352-csrf`: State-changing HTTP POST endpoint lacking CSRF token verification.
8. `cwe-434-unrestricted-file-upload`: Unchecked multi-part file upload written to disk.
9. `cwe-502-deserialization-of-untrusted-data`: Unsafe deserialization of payload from request body.
10. `cwe-918-ssrf`: HTTP client request to user-supplied URL in request parameter.

## 3. Sample Architecture per Class

- `vuln_variant_1`: Single-route handler receiving request parameter and executing sink directly.
- `vuln_variant_2`: Controller method delegating to service helper.
- `negative_1`: Safe handler with parameter validation, type coercion, or parameterized API.
- `vuln_interproc_1`: Multi-hop service/repository call chain passing request data to sink.
- `negative_interproc_1`: Multi-hop flow with intermediate validation guard.
