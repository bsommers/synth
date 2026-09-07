const std = @import("std");
const sink = @import("sink.zig");

/// The attacker-controlled index is derived here and crosses into another file.
pub fn handleReadingRequest(buf: []u8, raw_index: []const u8, value: u8) void {
    // SOURCE: CWE-787
    const index = std.fmt.parseInt(usize, raw_index, 10) catch 0;
    sink.storeReading(buf, index, value);
}
