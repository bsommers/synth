const std = @import("std");

extern fn dbExec(query: [*:0]const u8) c_int;

fn runQuery(query: [*:0]const u8) c_int {
    // GOLD: CWE-089
    return dbExec(query);
}

fn lookup(allocator: std.mem.Allocator, username: []const u8) !c_int {
    const query = try std.fmt.allocPrintZ(allocator, "SELECT * FROM users WHERE name = '{s}'", .{username});
    defer allocator.free(query);
    return runQuery(query.ptr);
}

pub fn handleProfileRequest(allocator: std.mem.Allocator, username: []const u8) !c_int {
    // SOURCE: CWE-089
    return lookup(allocator, username);
}
