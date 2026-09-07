const std = @import("std");

fn loadReading(buf: []const u8, index: usize) u8 {
    @setRuntimeSafety(false);
    return buf.ptr[index];
}

/// Sanitizer lives here, one hop before the sink: an out-of-range index never reaches the read.
fn checkAndFetch(buf: []const u8, index: usize) u8 {
    if (index >= buf.len) {
        return 0;
    }
    return loadReading(buf, index);
}

pub fn handleReadingRequest(buf: []const u8, user_supplied_index: usize) u8 {
    return checkAndFetch(buf, user_supplied_index);
}
