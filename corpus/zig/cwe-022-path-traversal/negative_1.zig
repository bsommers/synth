const std = @import("std");

fn readUserFile(allocator: std.mem.Allocator, base_dir: []const u8, user_filename: []const u8) ![]u8 {
    if (std.mem.indexOf(u8, user_filename, "..") != null) {
        return error.PathTraversalAttemptBlocked;
    }
    const path = try std.fmt.allocPrint(allocator, "{s}/{s}", .{ base_dir, user_filename });
    defer allocator.free(path);
    const real_base = try std.fs.cwd().realpathAlloc(allocator, base_dir);
    defer allocator.free(real_base);
    const real_path = try std.fs.cwd().realpathAlloc(allocator, path);
    defer allocator.free(real_path);
    if (!std.mem.startsWith(u8, real_path, real_base)) {
        return error.PathTraversalAttemptBlocked;
    }
    return std.fs.cwd().readFileAlloc(allocator, real_path, std.math.maxInt(usize));
}
