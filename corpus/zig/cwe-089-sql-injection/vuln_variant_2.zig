const std = @import("std");

fn buildQuery(allocator: std.mem.Allocator, username: []const u8) ![]u8 {
    // GOLD: CWE-089
    return std.mem.concat(allocator, u8, &.{ "SELECT * FROM users WHERE name = '", username, "'" });
}
