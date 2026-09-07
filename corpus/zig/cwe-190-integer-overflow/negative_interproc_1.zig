const std = @import("std");

fn allocateBatch(allocator: std.mem.Allocator, item_count: u32, item_size: u32) ![]u8 {
    const total = item_count *% item_size;
    return allocator.alloc(u8, total);
}

/// Sanitizer lives here, one hop before the sink: a product that would wrap is rejected before the
/// arithmetic runs. The sink above is byte-identical to the vulnerable sample's.
fn checkAndPrepare(allocator: std.mem.Allocator, item_count: u32, item_size: u32) ![]u8 {
    _ = std.math.mul(u32, item_count, item_size) catch return error.AllocationSizeWouldOverflow;
    return allocateBatch(allocator, item_count, item_size);
}

pub fn handleAllocationRequest(allocator: std.mem.Allocator, item_count: u32, item_size: u32) ![]u8 {
    return checkAndPrepare(allocator, item_count, item_size);
}
