const std = @import("std");

var balance: i64 = 0;

fn withdraw(amount: i64) bool {
    // GOLD: CWE-362
    if (balance >= amount) {
        balance -= amount;
        return true;
    }
    return false;
}
