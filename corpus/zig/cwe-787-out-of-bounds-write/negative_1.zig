const std = @import("std");

fn writeAt(buf: []u8, idx: usize, val: u8) void {
    buf[idx] = val;
}
