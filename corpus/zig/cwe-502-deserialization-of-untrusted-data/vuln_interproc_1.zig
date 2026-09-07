const std = @import("std");

const Session = extern struct {
    user_id: u32,
    is_admin: bool,
};

fn load(bytes: []const u8) *const Session {
    @setRuntimeSafety(false);
    // GOLD: CWE-502
    return @ptrCast(@alignCast(bytes.ptr));
}

fn decodeSession(raw: []const u8) *const Session {
    return load(raw);
}

pub fn handleSessionCookie(untrusted_bytes: []const u8) *const Session {
    // SOURCE: CWE-502
    return decodeSession(untrusted_bytes);
}
