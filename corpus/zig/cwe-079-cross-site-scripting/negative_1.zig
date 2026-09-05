const std = @import("std");

fn renderGreeting(allocator: std.mem.Allocator, username: []const u8) ![]u8 {
    const escaped = try escapeHtml(allocator, username);
    defer allocator.free(escaped);
    return std.fmt.allocPrint(allocator, "<h1>Welcome, {s}</h1>", .{escaped});
}

fn escapeHtml(allocator: std.mem.Allocator, input: []const u8) ![]u8 {
    var out = std.ArrayList(u8).init(allocator);
    for (input) |c| {
        switch (c) {
            '&' => try out.appendSlice("&amp;"),
            '<' => try out.appendSlice("&lt;"),
            '>' => try out.appendSlice("&gt;"),
            '"' => try out.appendSlice("&quot;"),
            '\'' => try out.appendSlice("&#x27;"),
            else => try out.append(c),
        }
    }
    return out.toOwnedSlice();
}
