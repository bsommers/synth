const std = @import("std");

fn readUserFile(allocator: std.mem.Allocator, base_dir: []const u8, user_filename: []const u8) ![]u8 {
    const path = try std.fmt.allocPrint(allocator, "{s}/{s}", .{ base_dir, user_filename });
    defer allocator.free(path);
    // GOLD: CWE-022
    return std.fs.cwd().readFileAlloc(allocator, path, std.math.maxInt(usize));
}
