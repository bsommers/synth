const std = @import("std");

fn pingHost(allocator: std.mem.Allocator, host: []const u8) !void {
    // GOLD: CWE-078
    var child = std.process.Child.init(&.{ "sh", "-c", host }, allocator);
    _ = try child.spawnAndWait();
}
