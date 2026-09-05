const std = @import("std");

fn resetAllPasswords(caller_is_authenticated_admin: bool) !void {
    if (!caller_is_authenticated_admin) {
        return error.AuthenticationRequired;
    }
    performReset();
}

fn performReset() void {}
