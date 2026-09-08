struct UserContext {
    int user_id;
    int tenant_id;
};

struct Invoice {
    int invoice_id;
    int tenant_id;
};

bool can_access_invoice(const UserContext& user, const Invoice& inv) {
    return user.tenant_id == inv.tenant_id;
}
