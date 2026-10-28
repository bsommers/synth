# Concurrency, Race Conditions & TOCTOU Companion Suite

## Overview
The Concurrency, Race Conditions & TOCTOU Suite (`corpus/concurrency-toctou/`) provides benchmark samples for concurrency hazards, check-then-act time-of-check to time-of-use (TOCTOU) file access flaws, and shared state mutations across threads, coroutines, and processes.

Static analyzers and LLM evaluators often struggle with these weaknesses because detection requires tracking execution synchronization and temporal windows between inspection and modification rather than matching single dangerous API signatures.

---

## Weakness Classes Covered

### 1. CWE-367: Time-of-check Time-of-use (TOCTOU) Filesystem Race Condition
- **Directory**: `corpus/concurrency-toctou/cwe-367-toctou-filesystem/`
- **Weakness Pattern**: Checking file state or permissions (via `access()`, `os.path.exists()`, or `os.path.islink()`) followed by opening the file (`fopen()`, `open()`). An attacker can replace the file or manipulate symlinks in the intervening time window.
- **Defensive Counterpart**: Atomic descriptor acquisition using POSIX `open` flags (`O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW`) followed by `fdopen`/`os.fdopen`.
- **Sample Structure**:
  - `vuln_variant_1.py`: Python `os.access(path, os.W_OK)` / `os.path.exists(path)` check followed by `open(path, "w")`.
  - `vuln_variant_2.c`: POSIX `access(filepath, W_OK)` check followed by `fopen(filepath, "w")`.
  - `negative_1.py`: Atomic `os.open` with `O_CREAT | O_EXCL | O_NOFOLLOW` followed by `os.fdopen`.
  - `negative_2.c`: POSIX `open` with `O_CREAT | O_EXCL | O_NOFOLLOW` followed by `fdopen`.
  - `vuln_interproc_1.py`: Caller checks symlink status and forwards path to helper opening file.
  - `negative_interproc_1.py`: Caller opens atomic file descriptor and passes fd to helper.
  - `vuln_crossfile_1/`: Multi-module sample with `checker.py` (`SOURCE: CWE-367`) and `writer.py` (`GOLD: CWE-367`).
  - `negative_crossfile_1/`: Multi-module sample with atomic fd handoff.

### 2. CWE-362: Shared State Race Condition (Threads & Goroutines)
- **Directory**: `corpus/concurrency-toctou/cwe-362-shared-state-race/`
- **Weakness Pattern**: Concurrent goroutines or Java threads performing check-then-act balance or state mutations on shared in-memory data structures without mutual exclusion or synchronization.
- **Defensive Counterpart**: Proper critical section serialization using `sync.Mutex` in Go and `synchronized` blocks/methods in Java.
- **Sample Structure**:
  - `vuln_variant_1.go`: Concurrent balance check and withdrawal on shared map without mutex.
  - `vuln_variant_2.java`: Concurrent account transfer without synchronization across worker threads.
  - `negative_1.go`: Thread-safe balance check and withdrawal guarded by `sync.Mutex`.
  - `negative_2.java`: Thread-safe transfer guarded by `synchronized`.
  - `vuln_interproc_1.go`: Caller reads unguarded shared state and delegates mutation to helper function.
  - `negative_interproc_1.go`: Mutex-guarded caller reading state and safely delegating mutation.

### 3. CWE-362: Asynchronous Coroutine & Multi-threaded Task Race Condition
- **Directory**: `corpus/concurrency-toctou/cwe-362-async-task-race/`
- **Weakness Pattern**: Python `asyncio` coroutines yielding execution via `await` after checking state, allowing interleaved tasks to invalidate preconditions before state mutation; C++ threads mutating shared counters/ledgers without synchronization.
- **Defensive Counterpart**: Coroutine serialization via `asyncio.Lock` and C++ RAII mutex locking via `std::lock_guard<std::mutex>`.
- **Sample Structure**:
  - `vuln_variant_1.py`: Async check-await-update coroutine lacking `asyncio.Lock`.
  - `vuln_variant_2.cpp`: C++ shared ledger mutation without `std::mutex`.
  - `negative_1.py`: Async critical section serialized using `async with self._lock:`.
  - `negative_2.cpp`: C++ critical section protected with `std::lock_guard<std::mutex>`.
  - `vuln_interproc_1.py`: Async caller reads inventory, awaits, and calls helper mutating shared state.
  - `negative_interproc_1.py`: Async caller acquires `asyncio.Lock` covering the check, await, and helper mutation.

---

## Evaluation & SARIF Artifacts
- **Ground Truth**: Derived deterministically via `python3 tools/generate_gold.py --language concurrency-toctou`.
- **SARIF Results**: 10 gold findings across 3 weakness classes (`CWE-367`, `CWE-362`), including 4 depth flow paths annotated with SARIF `codeFlows`.
- **Contract Verification**: Tested via `pytest tests/contract/test_concurrency_toctou_corpus.py`.
