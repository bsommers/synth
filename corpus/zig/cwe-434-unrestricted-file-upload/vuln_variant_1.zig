const std = @import("std");

fn saveUpload(dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    // GOLD: CWE-434
    try dir.writeFile(.{ .sub_path = filename, .data = content });
}
