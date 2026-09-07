const std = @import("std");

pub fn execute(allocator: std.mem.Allocator, command: []const u8) !void {
    // GOLD: CWE-078
    var child = std.process.Child.init(&.{ "sh", "-c", command }, allocator);
    _ = try child.spawnAndWait();
}
