const std = @import("std");

fn getValue(maybe_value: ?*const i32) i32 {
    return if (maybe_value) |v| v.* else 0;
}
