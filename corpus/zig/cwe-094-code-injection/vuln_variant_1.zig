const std = @import("std");

fn evaluateFormula(untrusted_addr: usize) void {
    @setRuntimeSafety(false);
    // GOLD: CWE-094
    const f: *const fn () void = @ptrFromInt(untrusted_addr);
    f();
}
