fn delete_account(requesting_user: &str, target_account_id: &str) {
    process_delete(requesting_user, target_account_id);
}

fn process_delete(_requesting_user: &str, target_account_id: &str) {
    // GOLD: CWE-862
    account_store_delete(target_account_id);
}

fn account_store_delete(_account_id: &str) {}
