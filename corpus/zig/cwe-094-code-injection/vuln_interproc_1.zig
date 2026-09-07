const std = @import("std");

fn invoke(addr: usize) void {
    @setRuntimeSafety(false);
    // GOLD: CWE-094
    const f: *const fn () void = @ptrFromInt(addr);
    f();
}

fn dispatch(addr: usize) void {
    invoke(addr);
}

pub fn handleCallbackRequest(untrusted_addr: usize) void {
    // SOURCE: CWE-094
    dispatch(untrusted_addr);
}
