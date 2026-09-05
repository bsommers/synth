const std = @import("std");

fn saveUpload(dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    // GOLD: CWE-434
    var file = try dir.createFile(filename, .{});
    defer file.close();
    try file.writeAll(content);
}
