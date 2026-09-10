# Data Model: ASP.NET Core Companion Mirror

## 1. Framework Ecosystem

| Mirror Directory | Base Language | Web Framework | Source Decorator / Signature | Tainted Extractors |
|---|---|---|---|---|
| `corpus/csharp-aspnet/` | C# | ASP.NET Core (Controller-based Web API) | `[ApiController]`, `[HttpGet]`, `[HttpPost]` | `[FromQuery]`, `[FromBody]`, `[FromRoute]` |

Every sample file's controller class carries `[ApiController]` — the required framework
annotation asserted by `tests/contract/test_framework_mirrors.py`, matching how `@RestController`
is required in every `corpus/java-spring/` file (including negatives and the CSRF class, which has
no depth pair).

## 2. Applicable Web & Flow-Bearing Weakness Classes (10, identical set to the other 4 mirrors)

1. `cwe-020-improper-input-validation`: Unvalidated redirect-target query parameter.
2. `cwe-022-path-traversal`: File read from a query-parameter-derived path.
3. `cwe-078-os-command-injection`: Shell execution from a query parameter.
4. `cwe-079-cross-site-scripting`: Unescaped reflection of a query parameter into an HTML response.
5. `cwe-089-sql-injection`: Dynamic SQL string concatenation from a query parameter.
6. `cwe-094-code-injection`: `CSharpScript.EvaluateAsync` on a request-supplied expression.
7. `cwe-352-csrf`: State-changing `[HttpPost]` action with no `[ValidateAntiForgeryToken]`.
8. `cwe-434-unrestricted-file-upload`: Unchecked upload write using the client-supplied filename.
9. `cwe-502-deserialization-of-untrusted-data`: `BinaryFormatter.Deserialize` on the request body stream.
10. `cwe-918-ssrf`: `HttpClient` request to a request-supplied URL.

Idioms are reused directly from the equivalent `corpus/csharp/cwe-*/vuln_variant_1.cs` and
`negative_1.cs` samples (Feature 013) — only the entrypoint wrapper changes, per the same pattern
`corpus/java-spring/` used against `corpus/java/`.

## 3. Sample Architecture per Class

- `vuln_variant_1`: Single `[HttpGet]`/`[HttpPost]` action receiving a bound request parameter and
  executing the sink directly in the action method.
- `vuln_variant_2`: Action delegating to a private helper method that contains the sink (same
  class), so the concatenation/composition and the sink call are one function apart even at
  "single-function" depth — matching the existing mirrors' `vuln_variant_2` shape.
- `vuln_variant_3` (CWE-078, 079, 089 only — `needs_3rd_variant` per `corpus/TAXONOMY.md`): a third
  idiom variant of the same class.
- `negative_1`: Safe action using parameterization, allow-listing, or encoding — no `GOLD:` marker.
- `vuln_interproc_1` / `negative_interproc_1`: The `[HttpGet]`/`[HttpPost]` action is the source
  (receives the bound parameter, marked `// SOURCE: CWE-XXX`), calls a private helper method one
  hop away whose sink line is marked `// GOLD: CWE-XXX`. Per the depth-sink-discipline invariant
  (`CLAUDE.md` §3, enforced by `tests/contract/test_depth_sink_discipline.py`), the sink line
  itself performs no string concatenation — composition happens in the action method, and the sink
  receives an already-built, opaque argument.
- `CWE-352` is the one exception (matching every other mirror): no `vuln_interproc_1` /
  `negative_interproc_1` pair. CSRF is a missing-control class, not a data-flow class — there is no
  source-to-sink distance to place a depth sample at.
