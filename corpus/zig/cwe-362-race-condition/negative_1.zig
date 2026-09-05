const std = @import("std");

var balance: i64 = 0;
var balance_mutex: std.Thread.Mutex = .{};

fn withdraw(amount: i64) bool {
    balance_mutex.lock();
    defer balance_mutex.unlock();
    if (balance >= amount) {
        balance -= amount;
        return true;
    }
    return false;
}
