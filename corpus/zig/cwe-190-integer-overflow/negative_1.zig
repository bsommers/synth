const std = @import("std");

fn totalSize(item_count: u32, item_size: u32) !u32 {
    return std.math.mul(u32, item_count, item_size);
}
