const std = @import("std");

const Session = extern struct {
    user_id: u32,
    is_admin: bool,
};

fn deserializeSession(untrusted_bytes: []const u8) !*const Session {
    if (untrusted_bytes.len < @sizeOf(Session)) {
        return error.BufferTooShortForSession;
    }
    @setRuntimeSafety(false);
    return @ptrCast(@alignCast(untrusted_bytes.ptr));
}
