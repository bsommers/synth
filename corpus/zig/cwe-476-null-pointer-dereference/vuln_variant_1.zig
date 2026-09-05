const std = @import("std");

fn getValue(maybe_value: ?*const i32) i32 {
    @setRuntimeSafety(false);
    // GOLD: CWE-476
    return maybe_value.?.*;
}
