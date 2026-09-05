const std = @import("std");

var counter: i64 = 0;

fn incrementWorker() void {
    var i: usize = 0;
    while (i < 1000) : (i += 1) {
        // GOLD: CWE-362
        counter += 1;
    }
}

fn runConcurrentIncrements() !void {
    const t1 = try std.Thread.spawn(.{}, incrementWorker, .{});
    const t2 = try std.Thread.spawn(.{}, incrementWorker, .{});
    t1.join();
    t2.join();
}
