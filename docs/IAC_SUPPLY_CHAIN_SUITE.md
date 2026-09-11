# Infrastructure-as-Code (IaC), Secrets & Supply-Chain Suite

## Overview
The IaC, Secrets & Supply-Chain Suite (`corpus/iac-supply-chain/`) benchmarks static analyzers, linters, and LLM code reviewers on infrastructure manifests, container definitions, environment secrets, and package dependency files.

---

## Weakness Classes & Manifest Formats

| Class | Technology / Format | Vulnerability Manifested | Defensive Twin |
|---|---|---|---|
| **CWE-276 (Insecure Permissions)** | Terraform (`.tf`) | Open ingress security group (`0.0.0.0/0` on port 22). | Ingress restricted to bastion subnet (`10.0.1.50/32`). |
| **CWE-276 (Insecure Permissions)** | Kubernetes (`.yaml`) | Container pod with `privileged: true`. | Container pod with non-root security context. |
| **CWE-798 (Hardcoded Credentials)** | Environment (`.env`) | Plaintext database password checked into config. | Variable substitution template (`${VAULT_DB_PASSWORD}`). |
| **CWE-798 (Hardcoded Credentials)** | Docker Compose (`.yml`) | Hardcoded container environment password. | Secret reference or environment variable mapping. |
| **CWE-829 (Untrusted Dependencies)** | npm (`package.json`) | Arbitrary shell execution in `postinstall` lifecycle hook. | Pinned dependency versions without lifecycle hooks. |
| **CWE-829 (Untrusted Dependencies)** | Python (`requirements.txt`) | Remote unpinned git repository dependency without integrity hash. | Pinned hash-checked package versions. |
