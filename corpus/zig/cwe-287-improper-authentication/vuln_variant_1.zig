const std = @import("std");

fn login(username: []const u8, password: []const u8, stored_password: []const u8) bool {
    _ = username;
    // GOLD: CWE-287
    return std.mem.eql(u8, password, stored_password);
}
