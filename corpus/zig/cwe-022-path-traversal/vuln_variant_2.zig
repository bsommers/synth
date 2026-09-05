const std = @import("std");

fn readUserFile(allocator: std.mem.Allocator, base_dir: std.fs.Dir, user_filename: []const u8) ![]u8 {
    // GOLD: CWE-022
    return base_dir.readFileAlloc(allocator, user_filename, std.math.maxInt(usize));
}
