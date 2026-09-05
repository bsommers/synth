const std = @import("std");

fn evaluateFormula(operation_name: []const u8, a: f64, b: f64) !f64 {
    if (std.mem.eql(u8, operation_name, "add")) return a + b;
    if (std.mem.eql(u8, operation_name, "subtract")) return a - b;
    if (std.mem.eql(u8, operation_name, "multiply")) return a * b;
    return error.UnsupportedOperation;
}
