// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): the same transmute-based
// invocation as vuln_variant_1/2, made sound by only ever transmuting an address drawn from a
// fixed, validated allow-list of known function pointers — never raw untrusted data.
fn known_operation_a() {}
fn known_operation_b() {}

fn allowed_addresses() -> [usize; 2] {
    [known_operation_a as usize, known_operation_b as usize]
}

fn evaluate_formula(requested_addr: usize) -> Result<(), &'static str> {
    if !allowed_addresses().contains(&requested_addr) {
        return Err("address not in the allow-list of known operations");
    }
    let f: fn() = unsafe { std::mem::transmute::<usize, fn()>(requested_addr) };
    f();
    Ok(())
}
