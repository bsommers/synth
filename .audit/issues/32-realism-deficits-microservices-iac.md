# [feature] Realism Expansion for Microservices, IaC, and Second-Order Flows

## Problem
`polyglot-microservices` contains mostly single-file scripts without gRPC, Protobuf, or message queues. `iac-supply-chain` contains only 6 vuln files without multi-module Terraform or CI/CD workflow security (`pull_request_target`). `stored-injection` lacks asynchronous worker sinks.

## Proposed fix
Expand `polyglot-microservices` to include gRPC/message queue flows and add CI/CD pipeline injection samples.

---
_Source: Benchmark Audit, 2026-09-11 (four-agent audit of master @ 16ec31a)._
