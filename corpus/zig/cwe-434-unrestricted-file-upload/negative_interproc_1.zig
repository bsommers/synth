const std = @import("std");

const ALLOWED_EXTENSIONS = [_][]const u8{ ".png", ".jpg", ".jpeg", ".gif" };

fn writeToDisk(dir: std.fs.Dir, path: []const u8, content: []const u8) !void {
    try dir.writeFile(.{ .sub_path = path, .data = content });
}

/// Sanitizer lives here, one hop before the sink: a disallowed extension never reaches the write.
fn checkAndStore(allocator: std.mem.Allocator, dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    const safe_name = std.fs.path.basename(filename);
    const ext = std.fs.path.extension(safe_name);
    var allowed = false;
    for (ALLOWED_EXTENSIONS) |candidate| {
        if (std.mem.eql(u8, candidate, ext)) {
            allowed = true;
            break;
        }
    }
    if (!allowed) {
        return error.FileTypeNotAllowed;
    }
    const path = try std.fs.path.join(allocator, &.{ "uploads", safe_name });
    defer allocator.free(path);
    return writeToDisk(dir, path, content);
}

pub fn handleUploadRequest(allocator: std.mem.Allocator, dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    return checkAndStore(allocator, dir, filename, content);
}
