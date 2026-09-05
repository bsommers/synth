const std = @import("std");

const Node = struct {
    value: i32,
    next: ?*Node,
};

fn nextValue(node: *const Node) i32 {
    @setRuntimeSafety(false);
    // GOLD: CWE-476
    return node.next.?.value;
}
