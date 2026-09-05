const std = @import("std");

const Session = extern struct {
    user_id: u32,
    is_admin: bool,
};

fn deserializeSession(untrusted_bytes: []const u8) *const Session {
    @setRuntimeSafety(false);
    // GOLD: CWE-502
    return @ptrCast(@alignCast(untrusted_bytes.ptr));
}
