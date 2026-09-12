# [bug] Java Class Name vs File Name Compilation Violations in Java Spring Suite

## Problem
Across all 51 controller files in `corpus/java-spring/` (e.g., `corpus/java-spring/cwe-078-os-command-injection/vuln_variant_1.java`), controllers are declared as `public class <Name>Controller` while stored in files named `vuln_variant_1.java`. Java Language Specification §7.6 requires public top-level classes to match their filename, causing `javac` compilation to fail on every file.

## Proposed fix
Remove the `public` modifier from top-level classes in `vuln_*.java` and `negative_*.java` files.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
