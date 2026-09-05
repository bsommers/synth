const std = @import("std");

fn buildQuery(writer: anytype, username: []const u8) !void {
    // GOLD: CWE-089
    try writer.print("SELECT * FROM users WHERE name = '{s}'", .{username});
}
