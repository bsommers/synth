fn transfer_funds(session_user: &str, to_account: &str, amount: f64) {
    process_transfer(session_user, to_account, amount);
}

fn process_transfer(session_user: &str, to_account: &str, amount: f64) {
    // GOLD: CWE-352
    ledger_transfer(session_user, to_account, amount);
}

fn ledger_transfer(_from: &str, _to: &str, _amount: f64) {}
