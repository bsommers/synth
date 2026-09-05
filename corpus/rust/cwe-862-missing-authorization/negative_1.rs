fn delete_account(
    _requesting_user: &str,
    requesting_user_is_admin: bool,
    target_account_id: &str,
) -> Result<(), &'static str> {
    if !requesting_user_is_admin {
        return Err("requesting user lacks admin role");
    }
    account_store_delete(target_account_id);
    Ok(())
}

fn account_store_delete(_account_id: &str) {}
