const std = @import("std");

fn pingHost(allocator: std.mem.Allocator, host: []const u8) !void {
    const command = try std.mem.concat(allocator, u8, &.{ "ping -c 1 ", host });
    defer allocator.free(command);
    // GOLD: CWE-078
    var child = std.process.Child.init(&.{ "bash", "-c", command }, allocator);
    _ = try child.spawnAndWait();
}
