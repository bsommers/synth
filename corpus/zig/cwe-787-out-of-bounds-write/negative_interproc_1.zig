const std = @import("std");

fn storeReading(buf: []u8, index: usize, value: u8) void {
    @setRuntimeSafety(false);
    buf.ptr[index] = value;
}

/// Sanitizer lives here, one hop before the sink: an out-of-range index never reaches the write.
/// The sink above is byte-identical to the vulnerable sample's.
fn checkAndRecord(buf: []u8, index: usize, value: u8) !void {
    if (index >= buf.len) {
        return error.IndexOutOfRange;
    }
    storeReading(buf, index, value);
}

pub fn handleReadingRequest(buf: []u8, user_supplied_index: usize, value: u8) !void {
    return checkAndRecord(buf, user_supplied_index, value);
}
