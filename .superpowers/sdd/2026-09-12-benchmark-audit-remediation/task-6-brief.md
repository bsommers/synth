### Task 6: Java Spring Package-Private Visibility & Framework Manifests (#67, #73)

**Files:**
- Modify: `corpus/java-spring/**/*.java` — remove `public` modifier from top-level class declarations
- Create: `corpus/go-gin/go.mod`, `corpus/javascript-express/package.json`, `corpus/csharp-aspnet/App.csproj`
- Test: `tests/contract/test_framework_mirrors.py`

**Background:**
Java Spring framework files incorrectly declare `public class` at top level. Spring controller, service, and component classes only need package-private visibility. Removing `public` makes taint flow visible without the public accessor overhead.
Additionally, framework corpus directories for go-gin, javascript-express, and csharp-aspnet lack build manifests, breaking any tooling that checks for valid project structure.

**Requirements:**
1. For each `*.java` in `corpus/java-spring/` find lines matching `^public class ` and change to `class ` (remove `public`). Only top-level class declarations — do not modify inner classes or interface declarations.
2. Create minimal manifests:
   - `corpus/go-gin/go.mod`: `module github.com/synth/go-gin\n\ngo 1.21\n`
   - `corpus/javascript-express/package.json`: `{"name": "synth-express", "version": "1.0.0", "dependencies": {"express": "^4.18.0"}}`
   - `corpus/csharp-aspnet/App.csproj`: minimal `.csproj` with `<Project Sdk="Microsoft.NET.Sdk.Web">` 
3. Run `pytest tests/contract/test_framework_mirrors.py -v` and verify all pass.
4. Run `pytest tests/ -q` to verify nothing broke.
5. Commit: `fix(corpus): remove public class modifier in java-spring and add framework manifests (#67, #73)`

**Output required:** Status (DONE/DONE_WITH_CONCERNS/BLOCKED), commit SHA, test output summary.
Write report to: `.superpowers/sdd/2026-09-12-benchmark-audit-remediation/task-6-report.md`
