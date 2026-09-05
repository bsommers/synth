const std = @import("std");
const crypto = std.crypto;

fn login(password: []const u8, stored_password: []const u8) bool {
    if (password.len != stored_password.len) return false;
    return crypto.timing_safe.eql([]const u8, password, stored_password);
}
