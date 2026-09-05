fn evaluate_formula(untrusted_addr: usize) {
    // GOLD: CWE-094
    // Reinterprets attacker-influenced data as a callable function pointer and invokes it —
    // memory-unsafe arbitrary code execution, Rust's `std`-only equivalent of a dynamic `eval`
    // (which the standard library has no primitive for at all).
    let f: fn() = unsafe { std::mem::transmute::<usize, fn()>(untrusted_addr) };
    f();
}
