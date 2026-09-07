const std = @import("std");

pub fn readFile(allocator: std.mem.Allocator, path: []const u8) ![]u8 {
    // GOLD: CWE-022
    return std.fs.cwd().readFileAlloc(allocator, path, std.math.maxInt(usize));
}
