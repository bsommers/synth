const std = @import("std");

fn writeAt(buf: []u8, idx: usize, val: u8) void {
    if (idx >= buf.len) return;
    @setRuntimeSafety(false);
    buf.ptr[idx] = val;
}
