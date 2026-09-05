const std = @import("std");

fn readAt(buf: []const u8, idx: usize) u8 {
    @setRuntimeSafety(false);
    // GOLD: CWE-125
    return buf.ptr[idx];
}
