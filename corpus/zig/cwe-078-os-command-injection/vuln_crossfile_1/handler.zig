const std = @import("std");
const sink = @import("sink.zig");

pub fn handleDiagnosticsRequest(allocator: std.mem.Allocator, host: []const u8) !void {
    const command = try std.fmt.allocPrint(allocator, "ping -c 1 {s}", .{host});
    defer allocator.free(command);
    return sink.execute(allocator, command);
}
