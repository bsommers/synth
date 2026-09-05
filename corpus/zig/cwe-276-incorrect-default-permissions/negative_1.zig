const std = @import("std");

fn createSecretFile(dir: std.fs.Dir, path: []const u8, content: []const u8) !void {
    var file = try dir.createFile(path, .{ .mode = 0o600 });
    defer file.close();
    try file.writeAll(content);
}
