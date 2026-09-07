fn invoke(addr: usize) {
    // GOLD: CWE-094
    let f: fn() = unsafe { std::mem::transmute::<usize, fn()>(addr) };
    f();
}

fn dispatch(addr: usize) {
    invoke(addr);
}

pub fn handle_callback_request(untrusted_addr: usize) {
    dispatch(untrusted_addr);
}
