const std = @import("std");

fn loadReading(buf: []const u8, index: usize) u8 {
    @setRuntimeSafety(false);
    // GOLD: CWE-125
    return buf.ptr[index];
}

fn fetch(buf: []const u8, index: usize) u8 {
    return loadReading(buf, index);
}

pub fn handleReadingRequest(buf: []const u8, user_supplied_index: usize) u8 {
    // SOURCE: CWE-125
    return fetch(buf, user_supplied_index);
}
