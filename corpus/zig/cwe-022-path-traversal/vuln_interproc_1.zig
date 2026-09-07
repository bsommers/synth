const std = @import("std");

fn readFile(allocator: std.mem.Allocator, path: []const u8) ![]u8 {
    // GOLD: CWE-022
    return std.fs.cwd().readFileAlloc(allocator, path, std.math.maxInt(usize));
}

fn resolveAndRead(allocator: std.mem.Allocator, base_dir: []const u8, user_filename: []const u8) ![]u8 {
    const path = try std.fmt.allocPrint(allocator, "{s}/{s}", .{ base_dir, user_filename });
    defer allocator.free(path);
    return readFile(allocator, path);
}

pub fn handleDownloadRequest(allocator: std.mem.Allocator, user_filename: []const u8) ![]u8 {
    // SOURCE: CWE-022
    return resolveAndRead(allocator, "/var/www/documents", user_filename);
}
