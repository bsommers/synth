struct UserContext {
    int user_id;
    int tenant_id;
};

struct Invoice {
    int invoice_id;
    int tenant_id;
};

bool can_access_invoice(const UserContext& user, const Invoice& inv) {
    // Flawed logic: only checks user_id without verifying tenant_id isolation
    // GOLD: CWE-863
    return user.user_id > 0;
}
