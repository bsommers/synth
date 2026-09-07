const std = @import("std");

fn allocateBatch(allocator: std.mem.Allocator, item_count: u32, item_size: u32) ![]u8 {
    // GOLD: CWE-190
    const total = item_count *% item_size;
    return allocator.alloc(u8, total);
}

fn prepareBatch(allocator: std.mem.Allocator, item_count: u32, item_size: u32) ![]u8 {
    return allocateBatch(allocator, item_count, item_size);
}

pub fn handleAllocationRequest(allocator: std.mem.Allocator, item_count: u32, item_size: u32) ![]u8 {
    // SOURCE: CWE-190
    return prepareBatch(allocator, item_count, item_size);
}
