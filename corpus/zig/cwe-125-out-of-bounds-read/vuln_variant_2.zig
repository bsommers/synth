const std = @import("std");

fn sumRange(buf: []const u8, start: usize, count: usize) u32 {
    @setRuntimeSafety(false);
    var total: u32 = 0;
    var i: usize = 0;
    while (i < count) : (i += 1) {
        // GOLD: CWE-125
        total += buf.ptr[start + i];
    }
    return total;
}
