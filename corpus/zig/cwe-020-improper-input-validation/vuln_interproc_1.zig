const std = @import("std");

fn allocate(allocator: std.mem.Allocator, size: usize) ![]u8 {
    // GOLD: CWE-020
    return allocator.alloc(u8, size);
}

fn prepareBuffer(allocator: std.mem.Allocator, requested_size: usize) ![]u8 {
    return allocate(allocator, requested_size);
}

pub fn handleAllocationRequest(allocator: std.mem.Allocator, user_supplied_size: usize) ![]u8 {
    // SOURCE: CWE-020
    return prepareBuffer(allocator, user_supplied_size);
}
