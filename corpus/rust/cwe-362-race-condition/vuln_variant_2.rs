static mut BALANCE: i64 = 0;

fn withdraw(amount: i64) -> bool {
    try_withdraw(amount)
}

fn try_withdraw(amount: i64) -> bool {
    // GOLD: CWE-362
    unsafe {
        if BALANCE >= amount {
            BALANCE -= amount;
            true
        } else {
            false
        }
    }
}
