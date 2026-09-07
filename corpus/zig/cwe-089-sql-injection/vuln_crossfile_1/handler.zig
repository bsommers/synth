const std = @import("std");
const sink = @import("sink.zig");

// The tainted query is composed here and leaves for another file.
pub fn handleProfileRequest(allocator: std.mem.Allocator, username: []const u8) !c_int {
    // SOURCE: CWE-089
    const query = try std.fmt.allocPrintZ(allocator, "SELECT * FROM users WHERE name = '{s}'", .{username});
    defer allocator.free(query);
    return sink.runQuery(query.ptr);
}
