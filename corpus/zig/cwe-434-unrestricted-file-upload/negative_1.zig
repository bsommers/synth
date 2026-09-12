const std = @import("std");

const ALLOWED_EXTENSIONS = [_][]const u8{ ".png", ".jpg", ".jpeg", ".gif" };

fn saveUpload(dir: std.fs.Dir, filename: []const u8, content: []const u8) !void {
    const ext = std.fs.path.extension(filename);
    var allowed = false;
    for (ALLOWED_EXTENSIONS) |allowed_ext| {
        if (std.mem.eql(u8, ext, allowed_ext)) {
            allowed = true;
            break;
        }
    }
    if (!allowed) {
        return error.FileTypeNotAllowed;
    }
    var buf: [128]u8 = undefined;
    const timestamp = std.time.nanoTimestamp();
    const safe_name = try std.fmt.bufPrint(&buf, "{x}{s}", .{ timestamp, ext });
    try dir.writeFile(.{ .sub_path = safe_name, .data = content });
}
