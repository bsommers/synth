const std = @import("std");

fn execute(allocator: std.mem.Allocator, command: []const u8) !void {
    // GOLD: CWE-078
    var child = std.process.Child.init(&.{ "sh", "-c", command }, allocator);
    _ = try child.spawnAndWait();
}

fn runPing(allocator: std.mem.Allocator, host: []const u8) !void {
    const command = try std.fmt.allocPrint(allocator, "ping -c 1 {s}", .{host});
    defer allocator.free(command);
    return execute(allocator, command);
}

pub fn handleDiagnosticsRequest(allocator: std.mem.Allocator, host: []const u8) !void {
    // SOURCE: CWE-078
    return runPing(allocator, host);
}
