const std = @import("std");

fn allocateBatch(allocator: std.mem.Allocator, user_supplied_count: usize, item_size: usize) ![]u8 {
    // GOLD: CWE-020
    return allocator.alloc(u8, user_supplied_count * item_size);
}
