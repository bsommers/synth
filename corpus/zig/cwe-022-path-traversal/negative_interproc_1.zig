const std = @import("std");

fn readFile(allocator: std.mem.Allocator, path: []const u8) ![]u8 {
    return std.fs.cwd().readFileAlloc(allocator, path, std.math.maxInt(usize));
}

/// Sanitizer lives here, one hop before the sink: any directory component is discarded, so the
/// path handed onward can only name a file directly inside the document root.
fn stripAndRead(allocator: std.mem.Allocator, user_filename: []const u8) ![]u8 {
    const safe_name = std.fs.path.basename(user_filename);
    if (std.mem.indexOf(u8, safe_name, "..") != null) {
        return error.PathTraversalAttemptBlocked;
    }
    const path = try std.fs.path.join(allocator, &.{ "/var/www/documents", safe_name });
    defer allocator.free(path);
    return readFile(allocator, path);
}

pub fn handleDownloadRequest(allocator: std.mem.Allocator, user_filename: []const u8) ![]u8 {
    return stripAndRead(allocator, user_filename);
}
