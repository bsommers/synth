const std = @import("std");

const Session = extern struct {
    user_id: u32,
    is_admin: bool,
};

fn load(bytes: []const u8) *const Session {
    @setRuntimeSafety(false);
    return @ptrCast(@alignCast(bytes.ptr));
}

/// Sanitizer lives here, one hop before the sink: a buffer too short to hold the struct is
/// rejected before any reinterpretation happens.
fn checkAndLoad(bytes: []const u8) !*const Session {
    if (bytes.len < @sizeOf(Session)) {
        return error.BufferTooShortForSession;
    }
    return load(bytes);
}

pub fn handleSessionCookie(bytes: []const u8) !*const Session {
    return checkAndLoad(bytes);
}
