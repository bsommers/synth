const std = @import("std");

const MAX_BUFFER: usize = 1 << 20;

fn allocate(allocator: std.mem.Allocator, size: usize) ![]u8 {
    return allocator.alloc(u8, size);
}

/// Sanitizer lives here, one hop before the sink: an out-of-range size never reaches the alloc.
fn checkAndPrepare(allocator: std.mem.Allocator, requested_size: usize) ![]u8 {
    if (requested_size == 0 or requested_size > MAX_BUFFER) {
        return error.RequestedSizeOutOfRange;
    }
    return allocate(allocator, requested_size);
}

pub fn handleAllocationRequest(allocator: std.mem.Allocator, user_supplied_size: usize) ![]u8 {
    return checkAndPrepare(allocator, user_supplied_size);
}
