// Ordinary negative: safe Rust's ownership model prevents this data race entirely without
// `unsafe` — shared mutable state goes through a `Mutex`, no raw `static mut` at all.
use std::sync::Mutex;

static BALANCE: Mutex<i64> = Mutex::new(0);

fn withdraw(amount: i64) -> bool {
    let mut balance = BALANCE.lock().unwrap();
    if *balance >= amount {
        *balance -= amount;
        true
    } else {
        false
    }
}
