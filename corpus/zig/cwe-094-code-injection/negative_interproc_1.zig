const std = @import("std");

fn knownOperationA() void {}
fn knownOperationB() void {}

fn invoke(addr: usize) void {
    @setRuntimeSafety(false);
    const f: *const fn () void = @ptrFromInt(addr);
    f();
}

/// Sanitizer lives here, one hop before the sink: only an address drawn from a fixed table of
/// server-defined functions is ever reinterpreted as callable.
fn checkAndDispatch(addr: usize) !void {
    const allowed = [_]usize{ @intFromPtr(&knownOperationA), @intFromPtr(&knownOperationB) };
    for (allowed) |a| {
        if (a == addr) {
            invoke(addr);
            return;
        }
    }
    return error.AddressNotInAllowlist;
}

pub fn handleCallbackRequest(requested_addr: usize) !void {
    return checkAndDispatch(requested_addr);
}
