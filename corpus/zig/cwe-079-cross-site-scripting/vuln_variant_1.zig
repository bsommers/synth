const std = @import("std");

fn renderGreeting(allocator: std.mem.Allocator, username: []const u8) ![]u8 {
    // GOLD: CWE-079
    return std.fmt.allocPrint(allocator, "<h1>Welcome, {s}</h1>", .{username});
}
