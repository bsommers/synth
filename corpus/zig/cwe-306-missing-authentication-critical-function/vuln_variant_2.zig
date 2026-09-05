const std = @import("std");

fn shutdownServer() void {
    // GOLD: CWE-306
    performShutdown();
}

fn performShutdown() void {}
