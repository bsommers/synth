const std = @import("std");

fn writeToDisk(dir: std.fs.Dir, path: []const u8, content: []const u8) !void {
    // GOLD: CWE-434
    try dir.writeFile(.{ .sub_path = path, .data = content });
}

fn store(allocator: std.mem.Allocator, dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    const path = try std.fmt.allocPrint(allocator, "uploads/{s}", .{filename});
    defer allocator.free(path);
    return writeToDisk(dir, path, content);
}

pub fn handleUploadRequest(allocator: std.mem.Allocator, dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    // SOURCE: CWE-434
    return store(allocator, dir, filename, content);
}
