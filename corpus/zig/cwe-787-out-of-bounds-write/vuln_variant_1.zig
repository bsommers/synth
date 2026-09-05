const std = @import("std");

fn writeAt(buf: []u8, idx: usize, val: u8) void {
    @setRuntimeSafety(false);
    // GOLD: CWE-787
    buf.ptr[idx] = val;
}
