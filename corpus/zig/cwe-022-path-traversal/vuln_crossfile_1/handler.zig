const std = @import("std");
const sink = @import("sink.zig");

pub fn handleDownloadRequest(allocator: std.mem.Allocator, user_filename: []const u8) ![]u8 {
    // SOURCE: CWE-022
    const path = try std.fmt.allocPrint(allocator, "/var/www/documents/{s}", .{user_filename});
    defer allocator.free(path);
    return sink.readFile(allocator, path);
}
