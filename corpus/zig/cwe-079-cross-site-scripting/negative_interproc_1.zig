const std = @import("std");

fn emit(writer: anytype, body: []const u8) !void {
    try writer.writeAll(body);
}

fn escapeHtml(allocator: std.mem.Allocator, input: []const u8) ![]u8 {
    var out = std.ArrayList(u8).init(allocator);
    for (input) |c| {
        switch (c) {
            '&' => try out.appendSlice("&amp;"),
            '<' => try out.appendSlice("&lt;"),
            '>' => try out.appendSlice("&gt;"),
            '"' => try out.appendSlice("&quot;"),
            else => try out.append(c),
        }
    }
    return out.toOwnedSlice();
}

/// Sanitizer lives here, one hop before the sink: markup is neutralized before composition.
fn escapeAndBuild(allocator: std.mem.Allocator, writer: anytype, username: []const u8) !void {
    const safe_name = try escapeHtml(allocator, username);
    defer allocator.free(safe_name);
    const body = try std.fmt.allocPrint(allocator, "<h1>Welcome, {s}</h1>", .{safe_name});
    defer allocator.free(body);
    return emit(writer, body);
}

pub fn handleProfilePage(allocator: std.mem.Allocator, writer: anytype, username: []const u8) !void {
    return escapeAndBuild(allocator, writer, username);
}
