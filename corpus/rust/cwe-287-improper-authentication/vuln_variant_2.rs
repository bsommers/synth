fn authenticate(username: &str, password: &str, client_claims_authenticated: bool) -> bool {
    check_authenticated(username, password, client_claims_authenticated)
}

fn check_authenticated(_username: &str, _password: &str, client_claims_authenticated: bool) -> bool {
    // GOLD: CWE-287
    client_claims_authenticated
}
