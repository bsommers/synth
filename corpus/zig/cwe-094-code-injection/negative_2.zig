const std = @import("std");

fn knownOperationA() void {}
fn knownOperationB() void {}

fn allowedAddresses() [2]usize {
    return .{ @intFromPtr(&knownOperationA), @intFromPtr(&knownOperationB) };
}

fn evaluateFormula(requested_addr: usize) !void {
    const allowed = allowedAddresses();
    var is_allowed = false;
    for (allowed) |addr| {
        if (addr == requested_addr) {
            is_allowed = true;
            break;
        }
    }
    if (!is_allowed) {
        return error.AddressNotInAllowlist;
    }
    @setRuntimeSafety(false);
    const f: *const fn () void = @ptrFromInt(requested_addr);
    f();
}
