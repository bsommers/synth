fn transfer_funds(
    session_user: &str,
    session_csrf_token: &str,
    request_csrf_token: &str,
    to_account: &str,
    amount: f64,
) -> Result<(), &'static str> {
    if session_csrf_token != request_csrf_token {
        return Err("invalid CSRF token");
    }
    ledger_transfer(session_user, to_account, amount);
    Ok(())
}

fn ledger_transfer(_from: &str, _to: &str, _amount: f64) {}
