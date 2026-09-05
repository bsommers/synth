const std = @import("std");

const MAX_SIZE: usize = 1 << 20;

fn allocateBuffer(allocator: std.mem.Allocator, user_supplied_size: usize) ![]u8 {
    if (user_supplied_size > MAX_SIZE) {
        return error.RequestedSizeTooLarge;
    }
    return allocator.alloc(u8, user_supplied_size);
}
