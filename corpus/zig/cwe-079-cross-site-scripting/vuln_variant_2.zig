const std = @import("std");

fn renderGreeting(allocator: std.mem.Allocator, username: []const u8) ![]u8 {
    // GOLD: CWE-079
    return std.mem.concat(allocator, u8, &.{ "<h1>Welcome, ", username, "</h1>" });
}
