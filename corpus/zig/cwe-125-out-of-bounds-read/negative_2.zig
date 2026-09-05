const std = @import("std");

fn readAt(buf: []const u8, idx: usize) u8 {
    if (idx >= buf.len) return 0;
    @setRuntimeSafety(false);
    return buf.ptr[idx];
}
