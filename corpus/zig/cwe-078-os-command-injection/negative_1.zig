const std = @import("std");

fn pingHost(allocator: std.mem.Allocator, host: []const u8) !void {
    var child = std.process.Child.init(&.{ "ping", "-c", "1", host }, allocator);
    _ = try child.spawnAndWait();
}
