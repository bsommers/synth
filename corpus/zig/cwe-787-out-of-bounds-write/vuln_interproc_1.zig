const std = @import("std");

fn storeReading(buf: []u8, index: usize, value: u8) void {
    @setRuntimeSafety(false);
    // GOLD: CWE-787
    buf.ptr[index] = value;
}

fn record(buf: []u8, index: usize, value: u8) void {
    storeReading(buf, index, value);
}

pub fn handleReadingRequest(buf: []u8, user_supplied_index: usize, value: u8) void {
    // SOURCE: CWE-787
    record(buf, user_supplied_index, value);
}
