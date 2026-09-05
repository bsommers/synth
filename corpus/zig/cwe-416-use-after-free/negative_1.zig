const std = @import("std");

fn allocateUseAndFree(allocator: std.mem.Allocator) i32 {
    const boxed = allocator.create(i32) catch unreachable;
    boxed.* = 42;
    const value = boxed.*;
    allocator.destroy(boxed);
    return value;
}
