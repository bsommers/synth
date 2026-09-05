const std = @import("std");

fn createSecretFile(dir: std.fs.Dir, path: []const u8, content: []const u8) !void {
    // GOLD: CWE-276
    var file = try dir.createFile(path, .{ .mode = 0o666 });
    defer file.close();
    try file.writeAll(content);
}
