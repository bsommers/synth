const std = @import("std");

fn fillRange(buf: []u8, start: usize, count: usize, val: u8) void {
    @setRuntimeSafety(false);
    var i: usize = 0;
    while (i < count) : (i += 1) {
        // GOLD: CWE-787
        buf.ptr[start + i] = val;
    }
}
