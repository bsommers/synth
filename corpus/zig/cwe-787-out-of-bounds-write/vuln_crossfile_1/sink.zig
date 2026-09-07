const std = @import("std");

/// No library call and no bounds check: only the index's origin, in another file, makes this
/// dangerous — so a name-based scanner has nothing to match on.
pub fn storeReading(buf: []u8, index: usize, value: u8) void {
    @setRuntimeSafety(false);
    // GOLD: CWE-787
    buf.ptr[index] = value;
}
