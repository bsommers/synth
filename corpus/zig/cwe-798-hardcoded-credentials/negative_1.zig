const std = @import("std");

fn connectToApi(allocator: std.mem.Allocator) !void {
    const api_key = try std.process.getEnvVarOwned(allocator, "API_KEY");
    defer allocator.free(api_key);
    authenticate(api_key);
}

fn authenticate(key: []const u8) void {
    _ = key;
}
