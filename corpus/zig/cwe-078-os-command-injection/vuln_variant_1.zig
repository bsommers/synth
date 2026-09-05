const std = @import("std");

fn pingHost(allocator: std.mem.Allocator, host: []const u8) !void {
    const command = try std.fmt.allocPrint(allocator, "ping -c 1 {s}", .{host});
    defer allocator.free(command);
    // GOLD: CWE-078
    var child = std.process.Child.init(&.{ "sh", "-c", command }, allocator);
    _ = try child.spawnAndWait();
}
