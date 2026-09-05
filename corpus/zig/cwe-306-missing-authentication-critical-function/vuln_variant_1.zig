const std = @import("std");

fn resetAllPasswords() void {
    // GOLD: CWE-306
    performReset();
}

fn performReset() void {}
