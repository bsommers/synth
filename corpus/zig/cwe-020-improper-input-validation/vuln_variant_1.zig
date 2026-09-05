const std = @import("std");

fn allocateBuffer(allocator: std.mem.Allocator, user_supplied_size: usize) ![]u8 {
    // GOLD: CWE-020
    return allocator.alloc(u8, user_supplied_size);
}
