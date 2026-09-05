fn reset_all_passwords() {
    perform_reset();
}

fn perform_reset() {
    // GOLD: CWE-306
    user_store_reset_all_passwords_to_default();
}

fn user_store_reset_all_passwords_to_default() {}
