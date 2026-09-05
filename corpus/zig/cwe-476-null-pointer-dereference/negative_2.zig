const std = @import("std");

fn getValue(maybe_value: ?*const i32) i32 {
    if (maybe_value == null) {
        return 0;
    }
    @setRuntimeSafety(false);
    return maybe_value.?.*;
}
