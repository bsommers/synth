# Design Document: C# / .NET Synthetic Vulnerability Corpus

**Feature**: 013-csharp-corpus  
**Date**: 2026-09-09  
**Status**: Approved  

---

## 1. Executive Overview

This design extends the Synth benchmark corpus to C# and modern .NET as the ninth language in the rollout, adhering to the project constitution's sequential language rollout discipline (Java, Go, Python, Rust, Zig, C, C++, and JavaScript are already complete).

C# represents the primary enterprise language for .NET Core and .NET framework applications. This feature establishes:
1. **Taxonomy Parity with Managed Runtimes**: 20 applicable CWE classes from the 2023 CWE Top 25 (omitting unmanaged memory safety classes `CWE-787`, `CWE-125`, `CWE-416`, identical to Java and Go).
2. **Ground Truth Consistency**: Exactly 57 gold findings in `corpus/csharp/gold.sarif.json` (37 single-function variants, 10 interprocedural depth variants, and 4 cross-file depth groups).
3. **Language-Specific False-Positive Discipline Axis**: .NET Safe API & Parameterization Discipline across 5 classes (`CWE-089`, `CWE-078`, `CWE-022`, `CWE-502`, `CWE-020`), measuring whether scanners distinguish compiler-transformed safe APIs from genuine injection/vulnerability sinks.

---

## 2. Architecture & Directory Structure

All C# source files will reside in `corpus/csharp/`, using modern C# (`.cs`) idioms:

```text
corpus/csharp/
├── gold.sarif.json                     # Generated SARIF v2.1.0 ground truth
├── cwe-020-improper-input-validation/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── negative_1.cs
│   ├── negative_2.cs                   # Safe API Discipline: Regex with explicit timeout
│   ├── vuln_interproc_1.cs
│   └── negative_interproc_1.cs
├── cwe-022-path-traversal/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── negative_1.cs
│   ├── negative_2.cs                   # Safe API Discipline: Canonicalized Path.GetFullPath check
│   ├── vuln_interproc_1.cs
│   ├── negative_interproc_1.cs
│   ├── vuln_crossfile_1/
│   │   ├── Handler.cs
│   │   └── Storage.cs
│   └── negative_crossfile_1/
│       ├── Handler.cs
│       └── Storage.cs
├── cwe-078-os-command-injection/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── vuln_variant_3.cs
│   ├── negative_1.cs
│   ├── negative_2.cs                   # Safe API Discipline: ProcessStartInfo.ArgumentList
│   ├── vuln_interproc_1.cs
│   ├── negative_interproc_1.cs
│   ├── vuln_crossfile_1/
│   │   ├── Controller.cs
│   │   └── Executor.cs
│   └── negative_crossfile_1/
│       ├── Controller.cs
│       └── Executor.cs
├── cwe-079-cross-site-scripting/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── vuln_variant_3.cs
│   ├── negative_1.cs
│   ├── vuln_interproc_1.cs
│   └── negative_interproc_1.cs
├── cwe-089-sql-injection/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── vuln_variant_3.cs
│   ├── negative_1.cs
│   ├── negative_2.cs                   # Safe API Discipline: FromSqlInterpolated FormattableString
│   ├── vuln_interproc_1.cs
│   ├── negative_interproc_1.cs
│   ├── vuln_crossfile_1/
│   │   ├── Service.cs
│   │   └── Repository.cs
│   └── negative_crossfile_1/
│       ├── Service.cs
│       └── Repository.cs
├── cwe-094-code-injection/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── negative_1.cs
│   ├── vuln_interproc_1.cs
│   ├── negative_interproc_1.cs
│   ├── vuln_crossfile_1/
│   │   ├── Parser.cs
│   │   └── Evaluator.cs
│   └── negative_crossfile_1/
│       ├── Parser.cs
│       └── Evaluator.cs
├── cwe-190-integer-overflow/
├── cwe-269-improper-privilege-management/
├── cwe-276-incorrect-default-permissions/
├── cwe-287-improper-authentication/
├── cwe-306-missing-authentication-critical-function/
├── cwe-352-csrf/
├── cwe-362-race-condition/
├── cwe-434-unrestricted-file-upload/
├── cwe-476-null-pointer-dereference/
├── cwe-502-deserialization-of-untrusted-data/
│   ├── vuln_variant_1.cs
│   ├── vuln_variant_2.cs
│   ├── negative_1.cs
│   ├── negative_2.cs                   # Safe API Discipline: System.Text.Json typed deserialization
│   ├── vuln_interproc_1.cs
│   └── negative_interproc_1.cs
├── cwe-798-hardcoded-credentials/
├── cwe-862-missing-authorization/
├── cwe-863-incorrect-authorization/
└── cwe-918-ssrf/
```

---

## 3. Marker & Contract Standards

1. **Vulnerability Sink**:
   ```csharp
   // GOLD: CWE-089
   var command = new SqlCommand("SELECT * FROM Users WHERE Name = '" + userInput + "'", conn);
   ```
2. **Depth Taint Source**:
   ```csharp
   // SOURCE: CWE-089
   public void ProcessUserInput(string untrustedParam)
   ```
3. **Clean / Negative Samples**: Contain 0 `GOLD:` and 0 `SOURCE:` markers.

---

## 4. False-Positive Discipline Axis: Safe API & Parameterization

Linters and AST pattern scanners often flag syntactic constructs like string interpolation `$"..."` or process invocations regardless of whether parameters are safely escaped or bounded.

The 5 discipline negative samples test:
1. **CWE-089**: `negative_2.cs` uses `FromSqlInterpolated($"SELECT * FROM Users WHERE Id = {id}")`. The C# compiler creates a `FormattableString` where parameters are bound safely, distinguishing this from `FromSqlRaw`.
2. **CWE-078**: `negative_2.cs` uses `ProcessStartInfo` with `ArgumentList.Add(userArg)` and `UseShellExecute = false`.
3. **CWE-022**: `negative_2.cs` canonicalizes untrusted filenames via `Path.GetFullPath` and asserts prefix matching against the permitted base directory.
4. **CWE-502**: `negative_2.cs` uses strongly-typed `System.Text.Json.JsonSerializer.Deserialize<SafeModel>()` with default safe options vs polymorphic `BinaryFormatter`.
5. **CWE-020**: `negative_2.cs` configures `Regex` with an explicit match timeout (`TimeSpan.FromSeconds(1)`), preventing ReDoS.

---

## 5. Tooling & Test Strategy

1. **`tools/generate_gold.py`**:
   - Add `csharp` to language choices.
   - Scan `.cs` files with comment prefix `//`.
2. **`tests/contract/test_corpus_self_consistency.py`**:
   - Parameterize for `csharp`.
3. **`tests/contract/test_csharp_discipline.py`**:
   - Verify `csharp_over_flagging_scanner.sarif.json` is penalized on all 5 discipline negative files.
4. **`tests/contract/test_gold_files_unchanged.py`**:
   - Pin SHA-256 for `corpus/csharp/gold.sarif.json`.
5. **`corpus/STATUS.md` & `corpus/TAXONOMY.md`**:
   - Document C# completion date and taxonomy mapping.
