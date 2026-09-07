fn known_operation_a() {}
fn known_operation_b() {}

fn invoke(addr: usize) {
    let f: fn() = unsafe { std::mem::transmute::<usize, fn()>(addr) };
    f();
}

/// Sanitizer lives here, one hop before the sink: only an address drawn from a fixed table of
/// server-defined functions is ever reinterpreted as callable.
fn check_and_dispatch(addr: usize) -> Result<(), &'static str> {
    let allowed = [known_operation_a as usize, known_operation_b as usize];
    if !allowed.contains(&addr) {
        return Err("address not in the allow-list of known operations");
    }
    invoke(addr);
    Ok(())
}

pub fn handle_callback_request(requested_addr: usize) -> Result<(), &'static str> {
    check_and_dispatch(requested_addr)
}
