const std = @import("std");

fn renderGreeting(writer: anytype, username: []const u8) !void {
    // GOLD: CWE-079
    try writer.print("<h1>Welcome, {s}</h1>", .{username});
}
