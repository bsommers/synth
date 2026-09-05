// Unsafe-Boundary Negative (specs/002-rust-corpus/data-model.md): the same `static mut` as
// vuln_variant_1/2, made sound by holding a `Mutex` guard around every access to it.
use std::sync::Mutex;

static mut BALANCE: i64 = 0;
static BALANCE_LOCK: Mutex<()> = Mutex::new(());

fn withdraw(amount: i64) -> bool {
    let _guard = BALANCE_LOCK.lock().unwrap();
    unsafe {
        if BALANCE >= amount {
            BALANCE -= amount;
            true
        } else {
            false
        }
    }
}
