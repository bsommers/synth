const std = @import("std");

const Session = struct {
    user_id: u32,
    is_admin: bool,
};

fn deserializeSession(untrusted_bytes: []const u8) !Session {
    if (untrusted_bytes.len < 5) return error.BufferTooShort;
    const user_id = std.mem.readInt(u32, untrusted_bytes[0..4], .little);
    const is_admin = untrusted_bytes[4] != 0;
    return Session{ .user_id = user_id, .is_admin = is_admin };
}
