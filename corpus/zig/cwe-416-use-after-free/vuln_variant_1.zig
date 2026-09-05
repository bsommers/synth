const std = @import("std");

fn useAfterFree(allocator: std.mem.Allocator) i32 {
    const boxed = allocator.create(i32) catch unreachable;
    boxed.* = 42;
    allocator.destroy(boxed);
    // GOLD: CWE-416
    return boxed.*;
}
