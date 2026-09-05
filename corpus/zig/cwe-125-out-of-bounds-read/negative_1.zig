const std = @import("std");

fn readAt(buf: []const u8, idx: usize) u8 {
    return buf[idx];
}
