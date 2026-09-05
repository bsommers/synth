const std = @import("std");

fn totalSize(item_count: u32, item_size: u32) u32 {
    // GOLD: CWE-190
    return item_count *% item_size;
}
