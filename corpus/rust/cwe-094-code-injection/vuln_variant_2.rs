fn evaluate_formula(untrusted_addr: usize) {
    invoke_dynamic(untrusted_addr);
}

fn invoke_dynamic(untrusted_addr: usize) {
    // GOLD: CWE-094
    let f: fn() = unsafe { std::mem::transmute::<usize, fn()>(untrusted_addr) };
    f();
}
