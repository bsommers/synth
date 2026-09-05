const std = @import("std");

fn nextOffset(current_offset: u32, increment: u32) u32 {
    // GOLD: CWE-190
    return current_offset +% increment;
}
