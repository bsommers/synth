# [feature] Polyglot Expansion and Modern LLM Injection Attack Vectors

## Problem
The `prompt-injection` and `adversarial` test suites are currently Python-only ($N=9$). They lack multi-line docstring injections, invisible Unicode steganography (zero-width spaces `\u200b`, bidirectional RTL override `\u202e`), HTML/Markdown exfiltration payloads, and tool-use hijacking directives targeting autonomous coding agents.

## Proposed fix
Port prompt-injection suites to Go, Java, and TypeScript, and add Unicode steganography and tool-use attack vectors.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
