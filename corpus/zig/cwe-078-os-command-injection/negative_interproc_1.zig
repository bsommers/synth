const std = @import("std");

fn runPing(allocator: std.mem.Allocator, host: []const u8) !void {
    var child = std.process.Child.init(&.{ "ping", "-c", "1", host }, allocator);
    _ = try child.spawnAndWait();
}

/// Sanitizer lives here, one hop before the sink: a host carrying shell metacharacters is
/// rejected, and the value is passed as its own argument rather than woven into a command.
fn validateAndPing(allocator: std.mem.Allocator, host: []const u8) !void {
    for (host) |c| {
        if (!std.ascii.isAlphanumeric(c) and c != '.' and c != '-') {
            return error.InvalidHost;
        }
    }
    return runPing(allocator, host);
}

pub fn handleDiagnosticsRequest(allocator: std.mem.Allocator, host: []const u8) !void {
    return validateAndPing(allocator, host);
}
