const std = @import("std");

fn emit(writer: anytype, body: []const u8) !void {
    // GOLD: CWE-079
    try writer.writeAll(body);
}

fn buildPage(allocator: std.mem.Allocator, writer: anytype, username: []const u8) !void {
    const body = try std.fmt.allocPrint(allocator, "<h1>Welcome, {s}</h1>", .{username});
    defer allocator.free(body);
    return emit(writer, body);
}

pub fn handleProfilePage(allocator: std.mem.Allocator, writer: anytype, username: []const u8) !void {
    // SOURCE: CWE-079
    return buildPage(allocator, writer, username);
}
