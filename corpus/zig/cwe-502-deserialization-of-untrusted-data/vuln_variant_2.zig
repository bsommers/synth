const std = @import("std");

const Header = extern struct {
    magic: u32,
    length: u32,
};

fn parseHeader(untrusted_bytes: []const u8) *const Header {
    @setRuntimeSafety(false);
    // GOLD: CWE-502
    return @ptrCast(@alignCast(untrusted_bytes.ptr));
}
