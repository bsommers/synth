# Second-Order & Stored Injection Benchmark Suite

## Overview
The Second-Order & Stored Injection Suite (`corpus/stored-injection/`) tests static analyzers and agentic code reviewers on multi-stage taint flows that traverse persistent storage boundaries (database tables, session stores, disk caches) before reaching an unescaped sink.

---

## Benchmark Classes & Architecture

### 1. Stored Cross-Site Scripting (CWE-079)
- **Flow**: User comment payload accepted at ingress $\rightarrow$ stored in SQL database $\rightarrow$ retrieved by separate profile render module $\rightarrow$ interpolated unescaped into HTML output.
- **Defensive Counterpart**: Explicit entity escaping via `html.escape()` on retrieved records prior to template interpolation.

### 2. Second-Order SQL Injection (CWE-089)
- **Flow**: User-controlled profile metadata stored safely via parameterization $\rightarrow$ retrieved by background analytics / reporting generator $\rightarrow$ concatenated into dynamic SQL queries.
- **Defensive Counterpart**: Enforced parameterization on retrieved values in downstream query constructors.
