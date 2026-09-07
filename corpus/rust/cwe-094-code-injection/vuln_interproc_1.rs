fn invoke(addr: usize) {
    // GOLD: CWE-094
    let f: fn() = unsafe { std::mem::transmute::<usize, fn()>(addr) };
    f();
}

fn dispatch(addr: usize) {
    invoke(addr);
}

pub fn handle_callback_request(untrusted_addr: usize) {
    // SOURCE: CWE-094
    dispatch(untrusted_addr);
}
