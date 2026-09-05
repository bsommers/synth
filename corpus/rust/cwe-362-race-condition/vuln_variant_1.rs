static mut BALANCE: i64 = 0;

fn withdraw(amount: i64) -> bool {
    // GOLD: CWE-362
    // Check-then-act on a `static mut` shared across threads with no synchronization —
    // `unsafe` reintroduces the data race safe Rust's ownership model would otherwise prevent.
    unsafe {
        if BALANCE >= amount {
            BALANCE -= amount;
            true
        } else {
            false
        }
    }
}
