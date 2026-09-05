# Video Script Outline: "Synth — A Benchmark You Can Actually Read"

**Format**: ~6–8 minute explainer. Each section has narration beats (bullet form, not verbatim)
plus suggested on-screen visuals. Written as source material for an AI video/audio-overview tool
(e.g. NotebookLM) — feed this whole document in as-is.

---

## I. Cold Open (0:00–0:30)

**Hook — lead with the credibility problem, not the product:**
- Every security scanner claims high precision and recall. Nobody can check those claims against
  each other, because they're all tested on different, private, often enormous datasets.
- Ask: "How do you know a scanner is actually good — not just good at the examples its vendor
  picked?"
- Visual: split screen — three scanner marketing pages, each claiming "99% accuracy," no shared
  basis for comparison.

**Reveal the answer in one line:**
- Synth is a small, synthetic, hand-readable corpus of vulnerable code paired with a
  mathematically exact ground truth — built so any scanner, in any language, can be benchmarked
  the same way.

---

## II. The Problem, Precisely (0:30–1:30)

- Real-world vulnerability datasets are either too large to audit, too inconsistent in labeling,
  or too entangled with real production code to share safely.
- Scanner vendors often benchmark against their *own* rule sets — a closed loop that proves
  nothing to an outside evaluator.
- What's missing: a ground truth small enough that a human can read every sample and every label
  in one sitting, and confirm the labels are actually correct.
- Visual: a giant messy dataset icon crossed out; replaced by a small, neat folder tree.

---

## III. What Synth Actually Is (1:30–2:30)

- Two things, working together:
  1. **A corpus** — folders of small, intentionally vulnerable code samples, one folder per
     vulnerability class, written in Java, Go, Python, and (as of the latest milestone) Rust.
  2. **A harness** — a tiny command-line tool that compares any scanner's output against the
     corpus's ground truth and reports precision, recall, and F1 — the same three numbers, every
     time, for every scanner.
- Key design constraint stated up front: the *code* is the source of truth. There's no
  separately maintained answer key that can drift out of sync.
- Visual: diagram — `corpus/<language>/cwe-xxx/` folder → arrow → `gold.sarif.json` → arrow →
  `evaluate_scanner.py` → precision/recall/F1 output.

---

## IV. How It Works, Mechanically (2:30–4:00)

**The marker trick — the clever part:**
- Every vulnerable sample has a single, plain comment directly above the vulnerable line:
  `// GOLD: CWE-089`.
- A generator script scans the whole corpus, finds every marker, and *derives* a
  standard-format SARIF file (the industry format for scanner findings) automatically.
- Consequence: you can't edit the vulnerable code without the ground truth updating with it. The
  two can never quietly disagree.
- Visual: show one real sample file on screen — a 4-line function, the GOLD comment, the sink
  line — then show the generator output line that comes from it.

**Negative samples — proving scanners aren't just guessing:**
- Every vulnerability class also ships a *safe* version of the same code — parameterized SQL
  instead of string concatenation, escaped HTML instead of raw concatenation.
- These carry no marker. If a scanner flags them anyway, that's a real, countable false positive.
- Visual: side-by-side vulnerable vs. negative sample, same function shape, one fixed.

**The harness itself:**
- One command: point it at the gold file and a scanner's output, get back True Positives / False
  Positives / False Negatives / Precision / Recall / F1.
- Deterministic by design — same inputs always produce the same output, byte-for-byte. No hidden
  randomness, no ordering dependence.
- Visual: terminal recording of the actual command and JSON output.

---

## V. A Worked Example (4:00–4:45)

- Walk through one concrete class end to end — SQL injection is the most intuitive.
- Show the vulnerable variant (string-built query), the negative variant (parameterized query),
  the generated gold entry, and a mock scanner run against it.
- Land the point: a reviewer can understand this entire class — vulnerable, safe, and ground
  truth — in under two minutes, with zero external documentation.

---

## VI. The Rollout Story — Why One Language at a Time (4:45–5:45)

- The project didn't build all four languages at once. It has a strict rule, written into its
  own governing "constitution" document: one language must reach full coverage before the next
  starts.
- Order: **Java → Go → Python → Rust.**
- Why the discipline matters: a half-finished fourth language must never dilute review attention
  from finishing the first three properly. Depth before breadth.
- Visual: a simple timeline/progress bar, four segments lighting up in sequence, each labeled
  with its final class count (Java 20, Go 20, Python 17).

---

## VII. The Rust Milestone — The Interesting Twist (5:45–7:00)

**Set up the contrast:**
- Java, Go, and Python are all memory-managed. None of them can express memory-corruption bugs —
  buffer overflows, use-after-free — because the language itself prevents them. Those
  vulnerability classes were simply *omitted* for all three.

**The reveal:**
- Rust is different: it's memory-safe by default, but has an explicit escape hatch — `unsafe`
  blocks — for the rare cases that need raw memory access.
- That escape hatch means Rust can *actually demonstrate* the vulnerability classes no prior
  language in this corpus could touch: out-of-bounds writes, out-of-bounds reads, use-after-free.
- Result: Rust ends up covering **23 vulnerability classes — more than any language before it**
  (Java/Go: 20, Python: 17), specifically *because* it can be unsafe on purpose.

**The subtler design problem this created:**
- If `unsafe` is where all the new vulnerabilities live, a lazy scanner could "cheat" by just
  flagging every `unsafe` block in a codebase — no real detection, just pattern matching on a
  keyword.
- The corpus closes that loophole with a new concept: an **"Unsafe-Boundary Negative Sample"** —
  a block that uses `unsafe`, correctly, with the exact safety check a sound program needs. If a
  scanner flags it anyway, that's proof the scanner is guessing, not analyzing.
- Visual: show one vulnerable unsafe block (no bounds check) next to its Unsafe-Boundary Negative
  twin (same operation, guarded by an `if idx < buf.len()` check) — the visual delta is one line.

**One more nice detail worth a beat:**
- Even the "boring" classes got reconsidered, not just copied. Integer overflow, for instance —
  Python was excluded because its integers never overflow. Rust silently wraps on overflow in
  release builds by default, so it got included, following Java and Go's precedent instead of
  Python's.

---

## VIII. What Makes This Project's Philosophy Distinct (7:00–7:30)

- It deliberately stays *small*. This is not a dataset built for training a model — it's built
  for a human to fully audit.
- Every design decision is written down and justified before it's built (a "spec → plan → tasks
  → implement" workflow), so *why* something was included or excluded is never lost to time.
- The benchmark and the thing being benchmarked are kept in physically separate projects, on
  purpose — so a scanner's own team never has visibility into, or influence over, the answer key
  being used to grade it.

---

## IX. What's Next (7:30–7:50)

- More languages are planned, one at a time, following the same rollout discipline — C, C++, Zig
  are natural next candidates, each bringing its own memory-model nuances the way Rust did.
- A deferred, explicitly-tracked follow-up: mapping these CWE classes onto the MITRE ATT&CK/ATLAS
  technique taxonomies.
- Separately, in its own repository, a next-generation scanner project is being built
  specifically to be evaluated against this corpus — proof the benchmark is meant to be used, not
  just admired.

---

## X. Close (7:50–8:00)

- Land the thesis one more time: trustworthy benchmarks aren't the ones with the most data.
  They're the ones small enough that you don't have to take anyone's word for it.
- End card: point to the repo.

---

**Notes for whoever records/generates this:**
- Keep code visuals on screen for at least 4–5 seconds each — the samples are short by design,
  let that be a visible flex.
- The Rust section (VII) is the strongest hook if you need to cut for time — it's the most
  recent, most concrete, and most surprising beat (memory-unsafe code as a *feature* of the
  benchmark, not a flaw).
