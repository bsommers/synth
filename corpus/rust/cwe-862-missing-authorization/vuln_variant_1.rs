fn delete_account(_requesting_user: &str, target_account_id: &str) {
    // GOLD: CWE-862
    account_store_delete(target_account_id);
}

fn account_store_delete(_account_id: &str) {}
