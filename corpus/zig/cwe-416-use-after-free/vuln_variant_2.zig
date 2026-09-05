const std = @import("std");

fn useAfterFree(allocator: std.mem.Allocator) void {
    const buf = allocator.alloc(u8, 16) catch unreachable;
    allocator.free(buf);
    // GOLD: CWE-416
    buf[0] = 1;
}
