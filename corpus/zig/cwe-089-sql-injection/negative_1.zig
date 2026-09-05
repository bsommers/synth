const std = @import("std");

const PreparedQuery = struct {
    sql: []const u8,
    params: []const []const u8,
};

fn buildQuery(username: []const u8) PreparedQuery {
    return .{
        .sql = "SELECT * FROM users WHERE name = ?",
        .params = &.{username},
    };
}
