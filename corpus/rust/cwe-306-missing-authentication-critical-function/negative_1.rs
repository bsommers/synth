struct AdminSession {
    valid: bool,
    is_admin: bool,
}

fn reset_all_passwords(session: Option<&AdminSession>) -> Result<(), &'static str> {
    match session {
        Some(s) if s.valid && s.is_admin => {
            user_store_reset_all_passwords_to_default();
            Ok(())
        }
        _ => Err("authenticated admin session required"),
    }
}

fn user_store_reset_all_passwords_to_default() {}
