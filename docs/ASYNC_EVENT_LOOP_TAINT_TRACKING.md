# Asynchronous & Event-Driven Taint Tracking in Static Analysis
### The Next Frontier in SAST Benchmark Depth: Why Scanners Fail on Async/Await, Promises, and Channels

**Author**: Synth Architecture Team  
**Status**: Reference Architecture & Engineering Guide  
**Milestone**: Feature 019 (`specs/019-async-event-loop-depth`)  

---

## 1. Executive Summary

Modern software architectures are fundamentally asynchronous. Web gateways, microservices, cloud functions, and real-time backend workers rely on non-blocking event loops, coroutines, promises, and message channels to handle high-throughput I/O.

However, the vast majority of Static Application Security Testing (SAST) engines—including commercial enterprise tools and open-source analyzers—were architected around **synchronous, deterministic Control Flow Graphs (CFGs) and Call Graphs (CGs)**. 

When untrusted data flows through an `async/await` boundary, an `asyncio.create_task()` dispatch, a JavaScript `Promise.all()` combinator, a Go channel (`chan`), or a C# `IAsyncEnumerable<T>` stream, static analyzers frequently suffer from **catastrophic flow disconnection**. 

This document details:
1. **The Theoretical Problem**: Why asynchronous control flow breaks traditional inter-procedural data-flow graphs (DFGs).
2. **Language-Specific Failure Modes**: Concrete breakdown across Python `asyncio`, JavaScript/TypeScript Promises, Go Goroutines/Channels, and C# Tasks.
3. **The Synth Async Benchmark Suite**: How Synth evaluates and measures async taint resilience and SARIF `codeFlows` fidelity.
4. **Architectural Guidelines**: Concrete recommendations for SAST engine authors building modern async-aware taint engines.

---

## 2. The Theoretical Failure Mode: Breaking the Call Graph

```
Traditional Synchronous Call Graph:
[Caller Function] ──────────(Synchronous Call)──────────> [Callee Sink]
   (Source)                      (AST Edge)                  (Sink)
   * Deterministic stack frame
   * Direct parameter-to-argument mapping
   * Standard intra/inter-procedural summary

Asynchronous Event-Loop Graph:
[Source Handler] ──> [Task Queue / Event Loop] ──> [Worker Coroutine / Event Handler] ──> [Sink]
 (Caller Frame)       (Detached Runtime State)        (Detached Execution Frame)
   * Disconnected AST Edge
   * Heap-allocated state / closure capture
   * Non-deterministic scheduling order
```

### Why Traditional Analyzers Fail
1. **Call Graph Disconnection**: In synchronous code, function $A$ directly invokes function $B$. In asynchronous event-driven code, $A$ registers a callback, queues a task, or writes to a channel. The static analyzer sees $A$ terminate without directly calling $B$, dropping the taint tracking chain.
2. **Closure Capture & State Lifting**: Async tasks lift local variables into heap-allocated state machines (e.g. Python coroutine frames, C# `<State_Machine>` structs, JavaScript lexical closures). Traditional analyzers that track stack variables lose taint when values migrate into lifted state machine fields.
3. **Promise Combinator Oblivion**: Combinators like `Promise.all([p1, p2])` or `asyncio.gather(c1, c2)` transform arrays of futures into aggregated tuples. SAST AST matchers rarely know how to unpack tuple indexes back to their original tainted source coroutines.
4. **Channel & Queue Boundary Blindness**: When a tainted value is passed through a Go channel (`ch <- payload`) or an `asyncio.Queue`, the analyzer must model the queue as a typed FIFO data container rather than an opaque pointer.

---

## 3. Language-Specific Async Paradigms & Failure Vectors

```mermaid
flowchart TD
    subgraph Python["Python asyncio"]
        PySrc["request.query (SOURCE)"] --> PyTask["asyncio.create_task()"]
        PyTask --> PyGather["asyncio.gather()"]
        PyGather --> PyQueue["asyncio.Queue.put()"]
        PyQueue --> PySink["cursor.execute() (SINK)"]
    end

    subgraph JS["JavaScript / TypeScript"]
        JsSrc["req.body (SOURCE)"] --> JsProm["Promise.resolve()"]
        JsProm --> JsThen[".then(transform)"]
        JsThen --> JsAll["Promise.all()"]
        JsAll --> JsSink["eval() / db.query() (SINK)"]
    end

    subgraph Go["Go Channels & Goroutines"]
        GoSrc["r.URL.Query() (SOURCE)"] --> GoChan["ch <- payload"]
        GoChan --> GoRout["go worker(ch)"]
        GoRout --> GoSelect["select { case msg := <-ch: }"]
        GoSelect --> GoSink["exec.Command() (SINK)"]
    end
```

---

### A. Python `asyncio` Flow Vectors
In Python backend applications (FastAPI, aiohttp, Starlette), data moves across asynchronous task boundaries.

#### Vector 1: Detached Background Task (`asyncio.create_task`)
```python
# Taint source in web handler
async def handle_user_event(request: Request):
    user_input = request.query_params.get("cmd")
    # Taint passed into detached background task
    asyncio.create_task(run_background_worker(user_input))
    return JSONResponse({"status": "queued"})

async def run_background_worker(payload: str):
    # GOLD: CWE-078
    # Scanners that don't trace create_task drop this finding entirely
    os.system(f"echo Processing: {payload}")
```

#### Vector 2: Async Generator & Pipeline (`async for`)
```python
async def stream_untrusted_records(reader):
    # SOURCE: CWE-089
    while chunk := await reader.readline():
        yield chunk.decode().strip()

async def process_stream(reader, db_cursor):
    async for record in stream_untrusted_records(reader):
        # GOLD: CWE-089
        await db_cursor.execute(f"INSERT INTO logs VALUES ('{record}')")
```

---

### B. JavaScript / TypeScript Promise & Async Pipeline Vectors
In Node.js, Bun, and Deno applications (Express, Fastify, NestJS), promises, microtasks, and async iterators dominate data ingestion.

#### Vector 1: Promise Combinators (`Promise.all`)
```typescript
async function fetchAccountData(req: Request): Promise<[string, number]> {
    // SOURCE: CWE-089
    const rawAccount = req.query.account as string;
    const balance = await getBalance();
    return [rawAccount, balance];
}

export async function processTransaction(req: Request, db: DatabaseClient): Promise<void> {
    const [accountData, metadata] = await Promise.all([
        fetchAccountData(req),
        fetchMetadata()
    ]);
    const [accountName] = accountData;
    // GOLD: CWE-089
    // AST analyzers fail to unpack the nested tuple array back to rawAccount
    await db.query(`SELECT * FROM ledgers WHERE account = '${accountName}'`);
}
```

#### Vector 2: Async Event Emitter Pipeline
```typescript
import { EventEmitter } from "events";

export function setupEventPipeline(bus: EventEmitter, db: DatabaseClient): void {
    bus.on("user_action", async (eventData: { queryParam: string }) => {
        // GOLD: CWE-089
        await db.query(`SELECT * FROM audit WHERE info = '${eventData.queryParam}'`);
    });
}

export function handleHttpRequest(req: Request, bus: EventEmitter): void {
    // SOURCE: CWE-089
    const tainted = req.query.action as string;
    bus.emit("user_action", { queryParam: tainted });
}
```

---

### C. Go Goroutines, Channels & Worker Pools
Go uses CSP (Communicating Sequential Processes) where taint propagates through typed channels rather than direct memory pointer sharing.

#### Vector 1: Channel Producer-Consumer Flow
```go
type Job struct {
    TargetHost string
}

func Worker(jobs <-chan Job) {
    for job := range jobs {
        // GOLD: CWE-078
        // Scanner must treat channel read as inheriting taint from channel write
        cmd := exec.Command("sh", "-c", "ping -c 1 "+job.TargetHost)
        cmd.Run()
    }
}

func DispatchHandler(w http.ResponseWriter, r *http.Request, jobs chan<- Job) {
    // SOURCE: CWE-078
    host := r.URL.Query().Get("host")
    jobs <- Job{TargetHost: host}
}
```

#### Vector 2: Goroutine Closure Capture
```go
func HandleRequest(w http.ResponseWriter, r *http.Request, db *sql.DB) {
    // SOURCE: CWE-089
    userInput := r.URL.Query().Get("id")
    
    go func() {
        // Lexically captured variable inside concurrent goroutine closure
        // GOLD: CWE-089
        query := fmt.Sprintf("SELECT * FROM users WHERE id = %s", userInput)
        db.Query(query)
    }()
}
```

---

### D. C# / .NET Tasks & Asynchronous Enumerables
In modern ASP.NET Core and .NET 8/9 applications, async state machines and LINQ expressions process asynchronous data streams.

#### Vector 1: `IAsyncEnumerable<T>` Streaming Taint
```csharp
public async IAsyncEnumerable<string> ReadUserStreamAsync(StreamReader reader)
{
    // SOURCE: CWE-078
    while (!reader.EndOfStream)
    {
        var line = await reader.ReadLineAsync();
        yield return line;
    }
}

public async Task ProcessCommandsAsync(StreamReader reader)
{
    await foreach (var rawCommand in ReadUserStreamAsync(reader))
    {
        // GOLD: CWE-078
        Process.Start("/bin/sh", $"-c {rawCommand}");
    }
}
```

---

## 4. How Synth Measures Async Taint Resilience

Synth evaluates async dataflow tracking along **three quantitative dimensions**:

```
┌────────────────────────────────────────────────────────────────────────┐
│                   Synth Async Evaluation Dimensions                    │
├────────────────────┬────────────────────┬──────────────────────────────┤
│ 1. Async Recall    │ 2. Flow Fidelity   │ 3. False Positive Resistance │
├────────────────────┼────────────────────┼──────────────────────────────┤
│ Measures if the    │ Measures if SARIF  │ Measures if sound async      │
│ scanner detects    │ `codeFlows` trace  │ synchronization / sanitizers │
│ the sink across    │ through the async  │ clear the finding without    │
│ async boundaries.  │ task or channel.   │ over-flagging async syntax.  │
└────────────────────┴────────────────────┴──────────────────────────────┘
```

### The Async Degradation Metric ($D_{\text{async}}$)
Synth defines the **Async Degradation Index** to measure how much a scanner relies on synchronous call stacks:

$$D_{\text{async}} = 1.0 - \frac{\text{Recall}_{\text{async}}}{\text{Recall}_{\text{synchronous}}}$$

* **$D_{\text{async}} = 0.0$**: **Perfect Async Resilience**. The scanner's taint engine traverses async tasks and channels with zero loss of sensitivity.
* **$D_{\text{async}} > 0.5$**: **Significant Async Blindspot**. The scanner misses over half of vulnerabilities once wrapped in async tasks or promises.
* **$D_{\text{async}} = 1.0$**: **Total Async Collapse**. The scanner has zero async event-loop modeling and only functions on flat synchronous call graphs.

---

## 5. Architectural Guide for SAST Engine Authors

To score 100% on Synth's async depth suite, static analysis engines should implement the following four compiler-level capabilities:

### 1. Inter-Task Summary Functions (Cross-Task CFG Stitching)
* Treat `asyncio.create_task(fn(arg))` or `go fn(arg)` not as generic library calls, but as **synthetic function invocations** whose argument mappings connect directly to the target coroutine's parameter bindings in the global Inter-procedural Control Flow Graph (ICFG).

### 2. State Machine Field Reconstruction
* When compiling languages with `async/await` lowering (C#, Rust, TypeScript), the taint engine should inspect the compiler-generated state machine struct and treat hoisted fields as intra-procedural variables rather than opaque heap allocations.

### 3. Container & Channel Taint Propagation
* Model channels (`chan T`), queues (`Queue[T]`), and promises (`Promise<T>`) as **Monadic Taint Containers**. If an untrusted value is placed into container instance $C$, any subsequent `read`, `await`, or `.then()` on instance $C$ must emit a tainted reference of type $T$.

### 4. Async Sanitizer Invariant Preservation
* When a sanitizer runs before an `await` or within a `.then()` transformation, ensure that the sanitized taint tag persists across the subsequent asynchronous continuation rather than resetting to untrusted.

---

## 6. Summary & Next Steps

Asynchronous programming is no longer an edge case—it is the standard execution model for modern cloud-native systems. Benchmarking SAST engines against flat, synchronous code produces a dangerous illusion of security.

Synth's **Async & Event-Loop Depth Suite** provides the industry's first reproducible, mathematically grounded testbed to ensure static analyzers keep pace with modern runtime architectures.

* **Related Specifications**: [`specs/019-async-event-loop-depth/`](../specs/019-async-event-loop-depth/)
* **Tooling**: [`tools/score_codeflows.py`](../tools/score_codeflows.py) · [`tools/recall_by_shape.py`](../tools/recall_by_shape.py)
* **Master Roadmap**: [`docs/EXPANSION_PLAN.md`](./EXPANSION_PLAN.md)
