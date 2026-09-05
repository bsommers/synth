const std = @import("std");

fn invokeCallback(untrusted_addr: usize, arg: i32) i32 {
    @setRuntimeSafety(false);
    // GOLD: CWE-094
    const f: *const fn (i32) i32 = @ptrFromInt(untrusted_addr);
    return f(arg);
}
