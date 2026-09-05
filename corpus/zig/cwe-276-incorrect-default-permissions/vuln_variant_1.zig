const std = @import("std");

fn createSecretFile(dir: std.fs.Dir, path: []const u8, content: []const u8) !void {
    var file = try dir.createFile(path, .{});
    defer file.close();
    try file.writeAll(content);
    // GOLD: CWE-276
    try std.posix.fchmod(file.handle, 0o777);
}
